import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import {Prism as SyntaxHighlighter} from "react-syntax-highlighter"
import { oneDark } from "react-syntax-highlighter/dist/esm/styles/prism";

export default function MarkdownMessage({ content }) {
  return (
    <ReactMarkdown
      remarkPlugins={[remarkGfm]}
      components={{
        // Handle inline code and code blocks
        code({className, children, ...props}) {
          // Extract language from: language-python
          const match = /language-(\w+)/.exec(className || "");
          // Render fenced code block
          if (match) {
            return (
              <SyntaxHighlighter
                language={match[1]}
                style={oneDark}
                PreTag="div">
                {String(children).replace(/\n$/, "")}
              </SyntaxHighlighter>
            );
          }
          // Render inline code
          return (
            <code
              className="rounded bg-gray-200 px-1 py-0.5 text-sm"
              {...props}
            >
              {children}
            </code>
          );
        },
        // Paragraph
        p({ children }) {
          return (
            <p className="mb-3 last:mb-0">
              {children}
            </p>
          );
        },
        // Heading 1
        h1({ children }) {
          return (
            <h1 className="mb-4 text-2xl font-bold">
              {children}
            </h1>
          );
        },

        // Heading 2
        h2({ children }) {
          return (
            <h2 className="mb-3 text-xl font-bold">
              {children}
            </h2>
          );
        },


        // Heading 3
        h3({ children }) {
          return (
            <h3 className="mb-2 text-lg font-semibold">
              {children}
            </h3>
          );
        },

        // Unordered list
        ul({ children }) {
          return (
            <ul className="mb-3 list-disc pl-6">
              {children}
            </ul>
          );
        },

        // Ordered list
        ol({ children }) {
          return (
            <ol className="mb-3 list-decimal pl-6">
              {children}
            </ol>
          );
        },

        // Links
        a({ children, href }) {
          return (
            <a
              href={href}
              target="_blank"
              rel="noopener noreferrer"
              className="underline"
            >
              {children}
            </a>
          );
        },

      }}
    >
      {content}
    </ReactMarkdown>
  )
}