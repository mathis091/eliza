const { REST, Routes, SlashCommandBuilder } = require('discord.js');
const { token, clientId, guildId } = require('./config');

const commands = [
  new SlashCommandBuilder()
    .setName('chat')
    .setDescription('Open a private conversation with the bot'),
];

const rest = new REST({ version: '10' }).setToken(token);

(async () => {
  try {
    await rest.put(Routes.applicationGuildCommands(clientId, guildId), {
      body: commands,
    });
    console.log('commands deployed successfully');
  } catch (error) {
    console.error(error);
  }
})();