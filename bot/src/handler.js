const axios = require('axios');
const { backendUrl } = require('./config');

/**
 * Sends a user message to the FastAPI backend and returns the bot response.
 * @param {string} userMessage - The message sent by the user.
 * @param {string} userId - The Discord username of the sender.
 * @returns {Promise<string>} The bot's response text.
 */
module.exports = async function fetchResponse(userMessage, userId) {
    console.log(`Sending message to backend: ${userMessage} (userId: ${userId})`);
    const res = await axios.post(`${backendUrl}/chat`, {
        message: userMessage,
        user_id: userId
    });
    console.log(`Received response from backend: ${res.data.response}`);
    return res.data.response;
};