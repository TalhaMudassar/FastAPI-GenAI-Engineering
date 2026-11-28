"use client";
import { useEffect, useRef, useState } from "react";

export default function Home() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const messagesEndRef = useRef(null);
  useEffect(()=>{
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth"
    })
  }, [messages])

  const sendMessage = async () => {
    if(!message.trim()){
      return
    }
    const userMessage = message
    setMessages((previousMessages) => [...previousMessages, {
      role: "user",
      content: userMessage
    }])

    setMessage("")

    const apiUrl = process.env.NEXT_PUBLIC_API_URL

    const result = await fetch(`${apiUrl}/chat`, {
      method : "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message: userMessage})
    })
    const data = await result.json();
    setMessages((previousMessages) => [...previousMessages, {
      role: "assistant",
      content: data.response
    }])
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
                  {chatMessage.content}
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
