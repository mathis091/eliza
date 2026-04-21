const { Client, GatewayIntentBits, ChannelType } = require('discord.js');
const { token, channelId } = require('./config');
const fetchResponse = require('./handler');

const client = new Client({
    intents: [
        GatewayIntentBits.Guilds,
        GatewayIntentBits.GuildMessages,
        GatewayIntentBits.MessageContent,
    ],
});

client.once('clientReady', () => {
    console.log(`${client.user.username} is online !`);
});

const userThreadMap = new Map();

async function getOrCreateThread(channel, user) {
    if (userThreadMap.has(user.id)) {
        const cachedThreadId = userThreadMap.get(user.id);
        try {
            const cachedThread = await channel.threads.fetch(cachedThreadId);
            if (cachedThread) return cachedThread;
        } catch {
            userThreadMap.delete(user.id);
        }
    } 

    const activeThreads = await channel.threads.fetchActive();
    const existingThread = activeThreads.threads.find(
        (t) => t.name === `Chat - ${user.username}`
    );

    if (existingThread) {
        userThreadMap.set(user.id, existingThread.id);
        return existingThread;
    }

    const newThread = await channel.threads.create({
        name: `Chat - ${user.username}`,
        type: ChannelType.PrivateThread,
    });

    await newThread.members.add(user.id);
  
    userThreadMap.set(user.id, newThread.id);
    return newThread;

}

// Handle slash commands
client.on('interactionCreate', async (interaction) => {
    if (!interaction.isChatInputCommand()) return;
    if (interaction.commandName !== 'chat') return;
    if (interaction.channelId !== channelId) return;

    await interaction.deferReply({ ephemeral: true });

    const thread = await getOrCreateThread(interaction.channel, interaction.user);

    try {
        await interaction.editReply({
            content: `Thread created : <#${thread.id}>. You can discuss with the bot !`,
        });
    } catch (err) {
        console.error(err);
        await interaction.editReply({
            content: "Sorry, I am currently unavailable.",
        });
    }
});

/**
 * Handles incoming messages.
 * Ignores bots and messages outside the configured channel.
 * Forwards user message to the backend and replies with the response.
 */
client.on('messageCreate', async (message) => {
    if (message.author.bot) return;
    if (!message.channel.isThread()) return;
    if (!message.channel.name.startsWith('Chat - ')) return;

    await message.channel.sendTyping();

    try {
        const reply = await fetchResponse(message.content, message.author.id);
        await message.reply(reply);
    } catch (err) {
        console.error(err);
        await message.reply("Désolé, je suis indisponible pour l'instant.");
    }
});

client.login(token);