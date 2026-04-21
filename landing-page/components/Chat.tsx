"use client";

import { FormEvent, useState } from "react";
import Image from "next/image";
import { Send, User } from "lucide-react";

type ChatMessage = {
  id: string;
  role: "user" | "bot";
  text: string;
};

type ChatProps = {
  className?: string;
};

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

const INITIAL_MESSAGES: ChatMessage[] = [
  {
    id: "bot-welcome",
    role: "bot",
    text: "Bonjour ! Je suis CastorBot, ton conseiller salle de bain Castorama. Tu prépares quel type de projet ?",
  },
];

export default function Chat({ className = "" }: ChatProps) {
  const [messages, setMessages] = useState<ChatMessage[]>(INITIAL_MESSAGES);
  const [inputValue, setInputValue] = useState("");
  const [isSending, setIsSending] = useState(false);
  const [sessionUserId] = useState(() => `landing-page-${Date.now()}`);

  const rootClassName = `w-full bg-primary-dark flex flex-col overflow-hidden ${className || "h-[560px]"}`.trim();

  const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();

    const trimmedMessage = inputValue.trim();
    if (!trimmedMessage || isSending) {
      return;
    }

    const userMessage: ChatMessage = {
      id: `${Date.now()}-user`,
      role: "user",
      text: trimmedMessage,
    };

    setMessages((prev) => [...prev, userMessage]);
    setInputValue("");
    setIsSending(true);

    try {
      const res = await fetch(`${API_BASE_URL}/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: trimmedMessage,
          user_id: sessionUserId,
        }),
      });

      if (!res.ok) {
        throw new Error(`API returned ${res.status}`);
      }

      const data: { response?: string } = await res.json();
      const botReply = data.response?.trim() || "Désolé, je suis indisponible pour l'instant.";

      setMessages((prev) => [
        ...prev,
        {
          id: `${Date.now()}-bot`,
          role: "bot",
          text: botReply,
        },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          id: `${Date.now()}-bot-error`,
          role: "bot",
          text: "Désolé, je suis indisponible pour l'instant.",
        },
      ]);
    } finally {
      setIsSending(false);
    }
  };

  return (
    <div className={rootClassName}>
      <div className="px-4 sm:px-6 py-4 sm:py-5 border-b border-white/10 flex items-center gap-3">
        <Image
          src="/CastorBot-Icon.png"
          alt="CastorBot"
          width={36}
          height={36}
          className="rounded-full object-cover flex-shrink-0"
        />
        <div className="flex-1">
          <p className="text-white text-sm font-medium">CastorBot</p>
          <div className="flex items-center gap-1.5">
            <span className="w-1.5 h-1.5 rounded-full bg-green-400 inline-block" />
            <span className="text-white/40 text-xs">En ligne</span>
          </div>
        </div>
      </div>

      <div className="flex-1 min-h-0 px-4 sm:px-6 py-5 sm:py-8 flex flex-col gap-4 overflow-y-auto overscroll-contain">
        {messages.map((message) => {
          if (message.role === "bot") {
            return (
              <div key={message.id} className="flex gap-3 items-end">
                <Image
                  src="/CastorBot-Icon.png"
                  alt="CastorBot"
                  width={32}
                  height={32}
                  className="rounded-full object-cover flex-shrink-0"
                />
                <div className="bg-white/10 backdrop-blur-sm text-white/90 text-sm px-4 py-3 rounded-2xl rounded-bl-sm max-w-[80%] sm:max-w-xs leading-relaxed break-words">
                  {message.text}
                </div>
              </div>
            );
          }

          return (
            <div key={message.id} className="flex gap-3 items-end justify-end">
              <div className="bg-primary/90 text-white/90 text-sm px-4 py-3 rounded-2xl rounded-br-sm max-w-[80%] sm:max-w-xs leading-relaxed break-words">
                {message.text}
              </div>
              <div className="w-8 h-8 rounded-full bg-white/20 flex items-center justify-center flex-shrink-0">
                <User size={14} color="white" />
              </div>
            </div>
          );
        })}

        {isSending && (
          <div className="flex gap-3 items-end">
            <Image
              src="/CastorBot-Icon.png"
              alt="CastorBot"
              width={32}
              height={32}
              className="rounded-full object-cover flex-shrink-0"
            />
            <div className="bg-white/10 backdrop-blur-sm text-white/60 text-sm px-4 py-3 rounded-2xl rounded-bl-sm max-w-[80%] sm:max-w-xs leading-relaxed break-words">
              <div className="flex space-x-2">
                {[0, 1, 2].map((i) => (
                  <div
                    key={i}
                    className="w-2 h-2 bg-white rounded-full animate-bounce"
                    style={{ animationDelay: `${i * 0.15}s` }}
                  />
                ))}
              </div>
            </div>
          </div>
        )}
      </div>

      <div className="flex-none px-4 sm:px-6 py-4 sm:py-5 border-t border-white/10">
        <form onSubmit={handleSubmit} className="flex gap-3 items-center bg-white/10 rounded-2xl px-4 py-3">
          <input
            type="text"
            placeholder="Pose ta question..."
            value={inputValue}
            onChange={(event) => setInputValue(event.target.value)}
            className="flex-1 min-w-0 bg-transparent text-white placeholder:text-white/30 text-sm outline-none"
          />
          <button
            type="submit"
            disabled={isSending || !inputValue.trim()}
            className="w-8 h-8 bg-primary rounded-xl flex items-center justify-center flex-shrink-0 hover:bg-primary/80 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <Send size={14} color="white" />
          </button>
        </form>
      </div>
    </div>
  );
}