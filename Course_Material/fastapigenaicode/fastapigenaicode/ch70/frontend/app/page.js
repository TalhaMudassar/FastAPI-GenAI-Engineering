"use client";
import { useState } from "react";

export default function Home() {
  const [message, setMessage] = useState("");
  const [response, setResponse] = useState("");

  const sendMessage = async () => {
    if(!message.trim()){
      return
    }
    const apiUrl = process.env.NEXT_PUBLIC_API_URL

    const result = await fetch(`${apiUrl}/chat`, {
      method : "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message: message})
    })
    const data = await result.json();
    setResponse(data.response)
  }

  return (
    <div className="flex flex-col flex-1 items-center justify-center bg-zinc-50 font-sans dark:bg-black">
      <main className="flex flex-1 w-full max-w-3xl flex-col items-center justify-between py-32 px-16 bg-white dark:bg-black sm:items-start">
        <div className="w-full">
          <h1 className="text-3xl font-bold mb-8">GenAI Application</h1>
          <textarea
            value={message}
            onChange={(event) =>
              setMessage(event.target.value)
            }
            placeholder="Ask something..."
            className="w-full border rounded-lg p-4 min-h-32"
          />
          <button
          onClick={sendMessage}
            className="mt-4 px-6 py-3 rounded-lg bg-green-600 text-white">
            Send
          </button>

          {response && (
            <div className="mt-8 border rounded-lg p-6">
              <h2 className="font-semibold mb-3">
                AI Response
              </h2>
              <p className="whitespace-pre-wrap">
                {response}
              </p>
          </div>
          )
          }
        </div>
      </main>
    </div>
  );
}
