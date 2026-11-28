"use client";
import { useEffect, useRef, useState } from "react";
import MarkdownMessage from "./components/MarkdownMessage";

export default function Home() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const messagesEndRef = useRef(null);
  useEffect(()=>{
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth"
    })
  }, [messages])

  const sendMessage = async () =>{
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
      {
        role: "assistant",
        content: "",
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
    });

    if (!result.ok) {
      throw new Error("Failed to generate response");
    }
    if (!result.body) {
      throw new Error("Response body is empty");
    }
    const reader = result.body.getReader();
    const decoder = new TextDecoder();
    while(true) {
      const {value, done } = await reader.read()
      if (done){
        break;
      }
      const chunk = decoder.decode(value, {stream: true})
      setMessages((previousMessages) => {
        const updatedMessages = [...previousMessages]
        const lastIndex = updatedMessages.length - 1
        const lastMessage = updatedMessages[lastIndex]
        updatedMessages[lastIndex] = {
          ...lastMessage,
          content: lastMessage.content + chunk
        }
        return updatedMessages
      })
    }
  }
  return (
    <main className="min-h-screen bg-gray-100 p-6">
      <div className="mx-auto flex h-[90vh] max-w-3xl flex-col rounded-xl bg-white shadow">

        <div className="border-b p-5">
          <h1 className="text-xl font-bold">
            GenAI Chat
          </h1>
          <p className="text-sm text-gray-500">
            Ask anything
          </p>
        </div>

        <div className="flex-1 space-y-4 overflow-y-auto p-6">
          {messages.length === 0 && (
            <div className="flex h-full items-center justify-center text-gray-400">
              Start a conversation
            </div>
          )}
          {messages.map((chatMessage, index) => (
            <div key={index} className={`flex ${
                chatMessage.role === "user"
                  ? "justify-end"
                  : "justify-start"
              }`}>
                <div className={`max-w-[75%] rounded-2xl px-4 py-3 ${
                  chatMessage.role === "user"
                    ? "bg-black text-white"
                    : "bg-gray-100 text-gray-900"
                  }`}>
                    {chatMessage.role === "assistant" ? (
                      // Render AI response as Markdown
                      <MarkdownMessage content={chatMessage.content} />
                    ) : (
                      // User message remains plain text
                      chatMessage.content
                    )}
                </div>
            </div>
          ))}
          <div ref={messagesEndRef} />
        </div>

        <div>
          <div>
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
              placeholder="Message..."
              rows={1}
              className="flex-1 resize-none rounded-xl border p-3 outline-none focus:ring-2"
            />
            <button
              onClick={sendMessage}
              className="rounded-xl bg-green-800 px-5 py-3 text-white"
            >Send</button>
          </div>
        </div>

      </div>
    </main>
  );
}
