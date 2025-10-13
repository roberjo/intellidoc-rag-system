/**
 * Chat page
 */

import React from 'react';
import Layout from '../components/Layout';
import ChatInterface from '../components/ChatInterface';

const Chat: React.FC = () => {
    return (
        <Layout>
            <div className="px-4 sm:px-0">
                <h1 className="text-3xl font-bold text-gray-900">Chat</h1>
                <p className="mt-2 text-sm text-gray-700">
                    Ask questions about your documents and get answers with source citations.
                </p>
            </div>

            <div className="mt-8">
                <ChatInterface />
            </div>
        </Layout>
    );
};

export default Chat;

