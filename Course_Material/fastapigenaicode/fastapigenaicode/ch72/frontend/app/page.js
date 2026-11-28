"use client";

import { useEffect, useRef, useState } from "react";

export default function Home() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);
  const textareaRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages]);

  const sendMessage = async () => {
    if (!message.trim() || isLoading) {
      return;
    }

    const userMessage = message.trim();
    setMessage("");
    setIsLoading(true);

    setMessages((previousMessages) => [
      ...previousMessages,
      {
        role: "user",
        content: userMessage,
      },
      {
        role: "assistant",
        content: "",
      },
    ]);

    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL;

      const result = await fetch(`${apiUrl}/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          prompt: userMessage,
        }),
      });

      if (!result.ok) {
        throw new Error("Failed to generate response");
      }

      if (!result.body) {
        throw new Error("Response body is empty");
      }

      const reader = result.body.getReader();
      const decoder = new TextDecoder();

      while (true) {
        const { value, done } = await reader.read();

        if (done) {
          break;
        }

        const chunk = decoder.decode(value, {
          stream: true,
        });

        setMessages((previousMessages) => {
          const updatedMessages = [...previousMessages];
          const lastIndex = updatedMessages.length - 1;
          const lastMessage = updatedMessages[lastIndex];

          updatedMessages[lastIndex] = {
            ...lastMessage,
            content: lastMessage.content + chunk,
          };

          return updatedMessages;
        });
      }
    } catch (error) {
      console.error(error);

      setMessages((previousMessages) => {
        const updatedMessages = [...previousMessages];
        const lastIndex = updatedMessages.length - 1;

        updatedMessages[lastIndex] = {
          role: "assistant",
          content:
            "Sorry, something went wrong. Please try again.",
        };

        return updatedMessages;
      });
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyDown = (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      sendMessage();
    }
  };

  return (
    <main className="min-h-screen bg-[#08090b] text-white">
      {/* Background decoration */}
      <div className="pointer-events-none fixed inset-0 overflow-hidden">
        <div className="absolute -left-32 -top-32 h-96 w-96 rounded-full bg-violet-600/20 blur-[120px]" />
        <div className="absolute -bottom-32 -right-32 h-96 w-96 rounded-full bg-blue-600/20 blur-[120px]" />
      </div>

      <div className="relative mx-auto flex h-screen max-w-5xl flex-col px-3 py-3 sm:px-6 sm:py-5">
        {/* Main container */}
        <div className="flex min-h-0 flex-1 flex-col overflow-hidden rounded-3xl border border-white/10 bg-white/[0.04] shadow-2xl shadow-black/40 backdrop-blur-xl">

          {/* Header */}
          <header className="flex items-center justify-between border-b border-white/10 px-5 py-4 sm:px-6">
            <div className="flex items-center gap-3">
              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-violet-500 to-blue-600 shadow-lg shadow-violet-500/20">
                <svg
                  width="21"
                  height="21"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="white"
                  strokeWidth="2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                >
                  <path d="M12 2a10 10 0 1 0 10 10" />
                  <path d="M12 6v6l4 2" />
                </svg>
              </div>

              <div>
                <h1 className="text-base font-semibold tracking-tight">
                  GenAI Chat
                </h1>
                <div className="flex items-center gap-1.5">
                  <span className="h-1.5 w-1.5 rounded-full bg-emerald-400 shadow-[0_0_8px_rgba(52,211,153,0.8)]" />
                  <p className="text-xs text-zinc-400">
                    AI assistant
                  </p>
                </div>
              </div>
            </div>

            <button
              onClick={() => setMessages([])}
              className="rounded-lg border border-white/10 bg-white/5 px-3 py-2 text-xs font-medium text-zinc-300 transition hover:bg-white/10 hover:text-white"
            >
              New chat
            </button>
          </header>

          {/* Messages */}
          <div className="min-h-0 flex-1 overflow-y-auto">
            <div className="mx-auto max-w-3xl px-4 py-8 sm:px-6">

              {/* Empty state */}
              {messages.length === 0 && (
                <div className="flex min-h-[65vh] flex-col items-center justify-center text-center">
                  <div className="mb-6 flex h-16 w-16 items-center justify-center rounded-2xl border border-white/10 bg-gradient-to-br from-violet-500/20 to-blue-500/20 shadow-xl">
                    <svg
                      width="30"
                      height="30"
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      strokeWidth="1.5"
                      className="text-violet-300"
                    >
                      <path d="M12 3v18" />
                      <path d="M3 12h18" />
                      <path d="m5.5 5.5 13 13" />
                      <path d="m18.5 5.5-13 13" />
                    </svg>
                  </div>

                  <h2 className="text-2xl font-semibold tracking-tight sm:text-3xl">
                    How can I help you?
                  </h2>

                  <p className="mt-3 max-w-md text-sm leading-6 text-zinc-500">
                    Ask a question, explore an idea, or start a
                    conversation with your AI assistant.
                  </p>

                  <div className="mt-8 grid w-full max-w-lg grid-cols-1 gap-2 sm:grid-cols-2">
                    {[
                      "Explain quantum computing",
                      "Write a Python function",
                      "Help me learn FastAPI",
                      "Give me a project idea",
                    ].map((suggestion) => (
                      <button
                        key={suggestion}
                        onClick={() => {
                          setMessage(suggestion);
                          textareaRef.current?.focus();
                        }}
                        className="rounded-xl border border-white/10 bg-white/[0.03] px-4 py-3 text-left text-sm text-zinc-400 transition hover:border-white/20 hover:bg-white/[0.07] hover:text-white"
                      >
                        {suggestion}
                      </button>
                    ))}
                  </div>
                </div>
              )}

              {/* Chat messages */}
              <div className="space-y-7">
                {messages.map((chatMessage, index) => {
                  const isUser = chatMessage.role === "user";

                  return (
                    <div
                      key={index}
                      className={`flex gap-3 ${
                        isUser
                          ? "justify-end"
                          : "justify-start"
                      }`}
                    >
                      {/* Assistant avatar */}
                      {!isUser && (
                        <div className="mt-1 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-gradient-to-br from-violet-500 to-blue-600 shadow-md shadow-violet-500/10">
                          <svg
                            width="16"
                            height="16"
                            viewBox="0 0 24 24"
                            fill="none"
                            stroke="white"
                            strokeWidth="2"
                            strokeLinecap="round"
                            strokeLinejoin="round"
                          >
                            <path d="M12 3v18" />
                            <path d="M3 12h18" />
                          </svg>
                        </div>
                      )}

                      <div
                        className={`max-w-[85%] sm:max-w-[75%] ${
                          isUser ? "order-first" : ""
                        }`}
                      >
                        <div
                          className={`rounded-2xl px-4 py-3 text-sm leading-7 ${
                            isUser
                              ? "rounded-br-md bg-gradient-to-br from-violet-600 to-indigo-600 text-white shadow-lg shadow-violet-900/20"
                              : "rounded-bl-md border border-white/10 bg-white/[0.05] text-zinc-200"
                          }`}
                        >
                          {chatMessage.content}

                          {/* Streaming cursor */}
                          {!isUser &&
                            isLoading &&
                            index === messages.length - 1 && (
                              <span className="ml-1 inline-block h-4 w-1 animate-pulse rounded-full bg-violet-400 align-middle" />
                            )}
                        </div>
                      </div>

                      {/* User avatar */}
                      {isUser && (
                        <div className="mt-1 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-zinc-700 text-xs font-semibold text-zinc-200">
                          You
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>

              <div ref={messagesEndRef} />
            </div>
          </div>

          {/* Input area */}
          <div className="border-t border-white/10 bg-black/10 p-3 sm:p-5">
            <div className="mx-auto max-w-3xl">
              <div className="relative flex items-end gap-2 rounded-2xl border border-white/10 bg-white/[0.06] p-2 shadow-xl shadow-black/20 transition focus-within:border-violet-500/40 focus-within:bg-white/[0.08]">
                <textarea
                  ref={textareaRef}
                  value={message}
                  onChange={(event) =>
                    setMessage(event.target.value)
                  }
                  onKeyDown={handleKeyDown}
                  placeholder="Message your AI assistant..."
                  rows={1}
                  disabled={isLoading}
                  className="max-h-32 min-h-[44px] flex-1 resize-none bg-transparent px-3 py-2.5 text-sm text-white placeholder-zinc-500 outline-none disabled:cursor-not-allowed disabled:opacity-50"
                />

                <button
                  onClick={sendMessage}
                  disabled={!message.trim() || isLoading}
                  className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-white text-black transition hover:bg-zinc-200 disabled:cursor-not-allowed disabled:bg-white/10 disabled:text-zinc-600"
                >
                  {isLoading ? (
                    <svg
                      className="h-4 w-4 animate-spin"
                      viewBox="0 0 24 24"
                      fill="none"
                    >
                      <circle
                        cx="12"
                        cy="12"
                        r="9"
                        stroke="currentColor"
                        strokeWidth="2"
                        strokeDasharray="30 20"
                      />
                    </svg>
                  ) : (
                    <svg
                      width="18"
                      height="18"
                      viewBox="0 0 24 24"
                      fill="none"
                      stroke="currentColor"
                      strokeWidth="2"
                      strokeLinecap="round"
                      strokeLinejoin="round"
                    >
                      <path d="m22 2-7 20-4-9-9-4Z" />
                      <path d="M22 2 11 13" />
                    </svg>
                  )}
                </button>
              </div>

              <p className="mt-2 text-center text-[11px] text-zinc-600">
                Press Enter to send · Shift + Enter for a new line
              </p>
            </div>
          </div>
        </div>
      </div>
    </main>
  );
}
