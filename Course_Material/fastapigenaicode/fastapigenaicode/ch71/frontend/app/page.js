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
<main className="min-h-screen bg-slate-950 p-4 sm:p-6">
  <div className="mx-auto flex h-[calc(100vh-2rem)] max-w-4xl flex-col overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 shadow-2xl sm:h-[90vh]">

    {/* Header */}
    <div className="flex items-center justify-between border-b border-slate-800 px-5 py-4 sm:px-6">
      <div className="flex items-center gap-3">

        {/* AI Icon */}
        <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-violet-500 to-indigo-600 text-white shadow-lg">
          <span className="text-lg font-bold">
            AI
          </span>
        </div>

        <div>
          <h1 className="text-base font-semibold text-white sm:text-lg">
            GenAI Chat
          </h1>

          <div className="flex items-center gap-2 text-xs text-slate-400">
            <span className="h-2 w-2 rounded-full bg-emerald-400" />
            AI Assistant
          </div>
        </div>

      </div>

      {/* Status */}
      <div className="hidden rounded-full border border-slate-700 bg-slate-800 px-3 py-1 text-xs text-slate-400 sm:block">
        Powered by OpenAI
      </div>
    </div>


    {/* Messages */}
    <div className="flex-1 space-y-6 overflow-y-auto px-4 py-6 sm:px-6">

      {/* Empty State */}
      {messages.length === 0 && (
        <div className="flex h-full flex-col items-center justify-center px-4 text-center">

          <div className="mb-5 flex h-16 w-16 items-center justify-center rounded-2xl bg-gradient-to-br from-violet-500/20 to-indigo-500/20 text-2xl">
            ✦
          </div>

          <h2 className="text-xl font-semibold text-white">
            How can I help you?
          </h2>

          <p className="mt-2 max-w-md text-sm text-slate-400">
            Ask a question, explain a concept, generate ideas,
            or start a conversation with AI.
          </p>

        </div>
      )}


      {/* Messages */}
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
            className={`flex max-w-[85%] items-start gap-3 sm:max-w-[75%] ${
              chatMessage.role === "user"
                ? "flex-row-reverse"
                : "flex-row"
            }`}
          >

            {/* Avatar */}
            <div
              className={`mt-1 flex h-8 w-8 shrink-0 items-center justify-center rounded-lg text-xs font-semibold ${
                chatMessage.role === "user"
                  ? "bg-slate-700 text-white"
                  : "bg-gradient-to-br from-violet-500 to-indigo-600 text-white"
              }`}
            >
              {chatMessage.role === "user" ? "U" : "AI"}
            </div>


            {/* Message Bubble */}
            <div
              className={`rounded-2xl px-4 py-3 text-sm leading-6 shadow-sm ${
                chatMessage.role === "user"
                  ? "rounded-tr-md bg-white text-slate-900"
                  : "rounded-tl-md border border-slate-800 bg-slate-800/80 text-slate-100"
              }`}
            >
              {chatMessage.content}
            </div>

          </div>

        </div>
      ))}


      {/* Auto Scroll Target */}
      <div ref={messagesEndRef} />

    </div>


    {/* Input Area */}
    <div className="border-t border-slate-800 bg-slate-900 p-4 sm:p-5">

      <div className="rounded-2xl border border-slate-700 bg-slate-800/70 p-2 shadow-lg transition focus-within:border-slate-500">

        <div className="flex items-end gap-2">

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
            placeholder="Message GenAI..."
            rows={1}
            className="max-h-32 min-h-[44px] flex-1 resize-none bg-transparent px-3 py-2.5 text-sm text-white outline-none placeholder:text-slate-500"
          />


          {/* Send Button */}
          <button
            onClick={sendMessage}
            className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-white text-slate-900 transition hover:bg-slate-200 active:scale-95"
          >
            <svg
              xmlns="http://www.w3.org/2000/svg"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              className="h-5 w-5"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                d="M22 2 11 13"
              />

              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                d="m22 2-7 20-4-9-9-4 20-7Z"
              />
            </svg>
          </button>

        </div>

      </div>

      <p className="mt-2 text-center text-[11px] text-slate-600">
        AI can make mistakes. Check important information.
      </p>

    </div>

  </div>
</main>
  );
}
