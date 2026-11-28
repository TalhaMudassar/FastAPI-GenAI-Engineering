"use client";
import { useEffect, useRef, useState} from "react";

export default function Home() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const messagesEndRef = useRef(null);
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages]);

  const sendMessage = async () => {
    if (!message.trim()) {
      return;
    }
    const userMessage = message;

    setMessage("");

    setMessages((previousMessages) => [
      ...previousMessages,
      {
        role: "user",
        content: userMessage,
      },
    ]);

    const apiUrl = process.env.NEXT_PUBLIC_API_URL;

    const result = await fetch(`${apiUrl}/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          prompt: userMessage,
        }),
      }
    );
    if (!result.ok) {
      throw new Error(
        "Failed to generate response"
      );
    }

    const data = await result.json();

    setMessages((previousMessages) => [
      ...previousMessages,
      {
        role: "assistant",
        content: data,
      },
    ]);
  };
  return (
    <main className="min-h-screen bg-gray-100 p-6">
      <div className="mx-auto flex h-[90vh] max-w-3xl flex-col rounded-xl bg-white shadow">
        <div className="border-b p-5">
          <h1 className="text-xl font-bold">
            GenAI Chat
          </h1>

          <p className="text-sm text-gray-500">
            Structured AI Responses
          </p>

        </div>

        <div className="flex-1 space-y-4 overflow-y-auto p-6">
          {messages.length === 0 && (
            <div className="flex h-full items-center justify-center text-gray-400">
              Start a conversation
            </div>
          )}
          {messages.map((chatMessage, index) => (
            <div
              key={index}
              className={`flex ${
                chatMessage.role === "user"
                  ? "justify-end"
                  : "justify-start"
              }`}
            >
              <div
                className={`max-w-[75%] rounded-2xl px-4 py-3 ${
                  chatMessage.role === "user"
                    ? "bg-black text-white"
                    : "bg-gray-100 text-gray-900"
                }`}
              >
                {chatMessage.role === "user" ? (

                  <p className="whitespace-pre-wrap">
                    {chatMessage.content}
                  </p>

                ) : (

                  <div>
                    <p className="mb-4">
                      {chatMessage.content.answer}
                    </p>

                    <div className="space-y-3">
                      {chatMessage.content.recommendations.map(
                        (product, productIndex) => (
                          <div
                            key={productIndex}
                            className="rounded-lg border bg-white p-4"
                          >
                            <h3 className="font-semibold">
                              {product.name}
                            </h3>
                            <p className="mt-1 text-sm text-gray-600">
                              {product.description}
                            </p>
                            <div className="mt-3 flex gap-4 text-sm">
                              <span>
                                ${product.price}
                              </span>

                              <span>
                                ⭐ {product.rating}
                              </span>
                            </div>
                          </div>
                        )
                      )}
                    </div>
                  </div>
                )}
              </div>
            </div>
          ))}
          <div ref={messagesEndRef} />
        </div>

        <div className="border-t p-4">
          <div className="flex gap-3">
            <textarea
              value={message}
              onChange={(event) =>
                setMessage(event.target.value)
              }
              onKeyDown={(event) => {
                if (
                  event.key === "Enter" &&
                  !event.shiftKey
                ) {
                  event.preventDefault();
                  sendMessage();
                }
              }}
              placeholder="Ask for product recommendations..."
              rows={1}
              className="flex-1 resize-none rounded-xl border p-3 outline-none focus:ring-2"
            />
            <button
              onClick={sendMessage}
              className="rounded-xl bg-green-800 px-5 py-3 text-white"
            >
              Send
            </button>
          </div>
        </div>
      </div>
    </main>
  );
}
