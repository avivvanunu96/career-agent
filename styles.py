"""Styling for the career chatbot Gradio app: CSS, the profile panel, and small UI behaviours."""

import json

EXAMPLES = [
    "Tell me about Aviv's background and experience.",
    "What kinds of projects Aviv worked on ",
    "How can I get in touch with Aviv ?",
    "Ping me",
]

# Content of the profile panel shown beside the chat. Edit freely: it is display-only.
PROFILE = {
    "name": "Aviv Vanunu",
    "initials": "AV",
    "role": "Software Engineer",
    "tagline": "Full-Stack · AWS Cloud · AI Engineering",
    "location": "Haifa, Israel",
    "bio": (
        "Six years at Intel designing and building full-stack and cloud systems on AWS. "
        "Now focused on LLM applications and multi-agent systems, and the engineering "
        "that makes them reliable in production."
    ),
    "stats": [
        {"value": "6", "label": "years at Intel"},
        {"value": "94", "label": "B.Sc. GPA"},
        {"value": "AWS", "label": "cloud architecture"},
    ],
    "highlights": [
        "Led the architecture of Autonomous Validation, a cross-organizational platform for Intel's global Wi-Fi teams",
        "Modernized a legacy app into Angular + Node.js on AWS with private VPC services",
        "Built multiple agentic LLM-powered tools in multiple frameworks",
    ],
    "skills": [
        "TypeScript", "Angular", "Node.js", "Python", "C#", "MongoDB", "AWS", "Docker", "Kubernetes",
        "PyTorch", "OpenAI Agents SDK", "LangGraph", "CrewAI", "MCP", "RAG", 
    ],
    "links": [
        {"label": "LinkedIn", "href": "https://www.linkedin.com/in/aviv-vanunu"},
    ],
    "contact_prompt": "How can I get in touch with Aviv ?",
}

CSS = """
/* =====================================================================
   Tokens. Light is the default; Gradio adds .dark to <body> in dark mode.
   ===================================================================== */
:root {
  --av-bg: #f5f6fa;
  --av-glow-1: rgba(79, 124, 255, 0.16);
  --av-glow-2: rgba(139, 92, 246, 0.12);
  --av-glow-3: rgba(236, 173, 10, 0.10);
  --av-surface: rgba(255, 255, 255, 0.86);
  --av-surface-solid: #ffffff;
  --av-surface-2: #f1f2f7;
  --av-border: rgba(20, 24, 40, 0.08);
  --av-border-strong: rgba(20, 24, 40, 0.16);
  --av-text: #12131a;
  --av-text-2: #3d404d;
  --av-muted: #6c7080;
  --av-blue: #3f6bff;
  --av-purple: #8b5cf6;
  --av-gold: #e0a106;
  --av-green: #16a34a;
  --av-grad: linear-gradient(135deg, #3f6bff 0%, #8b5cf6 100%);
  --av-shadow: 0 1px 2px rgba(16, 20, 40, 0.04), 0 12px 32px -12px rgba(16, 20, 40, 0.14);
  --av-shadow-lg: 0 2px 6px rgba(16, 20, 40, 0.04), 0 30px 60px -24px rgba(16, 20, 40, 0.22);
  --av-radius: 22px;
  --av-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  --av-display: "Plus Jakarta Sans", "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
}

body.dark {
  --av-bg: #08090d;
  --av-glow-1: rgba(79, 124, 255, 0.20);
  --av-glow-2: rgba(139, 92, 246, 0.18);
  --av-glow-3: rgba(236, 173, 10, 0.08);
  --av-surface: rgba(20, 22, 30, 0.72);
  --av-surface-solid: #12141b;
  --av-surface-2: #1a1d27;
  --av-border: rgba(255, 255, 255, 0.07);
  --av-border-strong: rgba(255, 255, 255, 0.14);
  --av-text: #eef0f6;
  --av-text-2: #c3c7d4;
  --av-muted: #8a8fa0;
  --av-blue: #6b8cff;
  --av-purple: #a78bfa;
  --av-gold: #f5b83d;
  --av-green: #4ade80;
  --av-grad: linear-gradient(135deg, #5b7cff 0%, #9b6bff 100%);
  --av-shadow: 0 1px 2px rgba(0, 0, 0, 0.4), 0 12px 32px -12px rgba(0, 0, 0, 0.6);
  --av-shadow-lg: 0 2px 6px rgba(0, 0, 0, 0.4), 0 30px 60px -24px rgba(0, 0, 0, 0.75);
}

/* =====================================================================
   Page
   ===================================================================== */
html, body, gradio-app { background: var(--av-bg) !important; }

body {
  background-image:
    radial-gradient(900px 520px at 8% -10%, var(--av-glow-1), transparent 65%),
    radial-gradient(800px 520px at 100% 0%, var(--av-glow-2), transparent 60%),
    radial-gradient(700px 420px at 50% 110%, var(--av-glow-3), transparent 60%) !important;
  background-attachment: fixed !important;
  -webkit-font-smoothing: antialiased;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

.gradio-container {
  background: transparent !important;
  color: var(--av-text) !important;
  font-family: var(--av-sans) !important;
  width: 100% !important;
  max-width: 1180px !important;
  margin: 0 auto !important;
  padding: 40px 28px 48px !important;
}

.gradio-container .main,
.gradio-container .wrap,
.gradio-container main,
.gradio-container .column,
.gradio-container .block,
.gradio-container .form,
.gradio-container .gr-group,
.gradio-container .styler {
  background: transparent !important;
  box-shadow: none !important;
}

::selection { background: var(--av-purple); color: #ffffff; }

/* =====================================================================
   Layout: profile panel (left) + chat card (right)
   ===================================================================== */
main.contain > .column.av-layout {
  display: grid !important;
  grid-template-columns: 340px minmax(0, 1fr);
  gap: 28px !important;
  align-items: start;
}

/* The chat card: Gradio's inner column holds title, description, chat and input */
main.contain > .column > .column {
  position: relative;
  gap: 0 !important;
  background: var(--av-surface) !important;
  border: 1px solid var(--av-border) !important;
  border-radius: var(--av-radius) !important;
  box-shadow: var(--av-shadow-lg) !important;
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  overflow: hidden;
  position: sticky !important;
  top: 24px;
}

/* =====================================================================
   Chat header (Gradio's title + description)
   ===================================================================== */
main.contain > .column > .column > .block:nth-child(1),
main.contain > .column > .column > .block:nth-child(2) {
  border: none !important;
  padding: 0 !important;
  margin: 0 !important;
}

main.contain > .column > .column > .block:nth-child(1) {
  padding: 20px 28px 0 !important;
}
main.contain > .column > .column > .block:nth-child(1),
main.contain > .column > .column > .block:nth-child(1) * { overflow: visible !important; }

/* "AI" badge left of the chat title */
.gradio-container h1::before {
  content: "AI";
  position: absolute;
  left: 0;
  top: 2px;
  width: 36px;
  height: 36px;
  border-radius: 12px;
  display: grid;
  place-items: center;
  background: var(--av-grad);
  color: #ffffff;
  font-family: var(--av-display);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.02em;
  box-shadow: 0 8px 18px -8px var(--av-purple);
}

main.contain > .column > .column > .block:nth-child(2) {
  padding: 0 28px 18px 76px !important;
  border-bottom: 1px solid var(--av-border) !important;
}

.gradio-container h1 {
  font-family: var(--av-display) !important;
  font-size: 17px !important;
  font-weight: 700 !important;
  letter-spacing: -0.01em !important;
  color: var(--av-text) !important;
  margin: 0 !important;
  padding: 0 0 0 48px !important;
  border: none !important;
  text-align: left !important;
  position: relative;
  line-height: 1.3 !important;
}

main.contain > .column > .column > .block:nth-child(2) p {
  margin: 0 !important;
  font-size: 13px !important;
  color: var(--av-muted) !important;
  display: flex;
  align-items: center;
  gap: 8px;
}

main.contain > .column > .column > .block:nth-child(2) p::before {
  content: "";
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--av-green);
  box-shadow: 0 0 0 3px color-mix(in srgb, var(--av-green) 22%, transparent);
  flex: 0 0 auto;
}

/* =====================================================================
   Conversation area
   ===================================================================== */
main.contain > .column > .column > .block.flex {
  border: none !important;
  padding: 0 !important;
  overflow: visible !important;
  height: min(64vh, 640px) !important;
  min-height: 420px !important;
}

.gradio-container .wrapper,
.gradio-container .bubble-wrap {
  background: transparent !important;
  border: none !important;
}

.gradio-container .bubble-wrap { padding: 20px 24px 8px !important; }

.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label { display: none !important; }

main.contain > .column > .column > .block.flex > [data-testid="status-tracker"] { display: none !important; }
.gradio-container .wrapper { overflow: visible !important; }

/* Top-right panel (share / clear / copy): moved up into the chat header row */
.gradio-container .top-panel {
  top: -58px !important;
  right: 20px !important;
  background: var(--av-surface-solid) !important;
  border: 1px solid var(--av-border) !important;
  border-radius: 10px !important;
  box-shadow: var(--av-shadow) !important;
  opacity: 0.7;
  transition: opacity 0.15s;
}
.gradio-container .top-panel:hover { opacity: 1; }

/* Message rows */
.message-row,
.message-row > div,
.message-row .role,
.message-wrap {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}

.message-wrap { gap: 6px !important; }

.message-row { margin: 6px 0 !important; }

.message-row .message,
.message-row .message-bubble {
  border: none !important;
  box-shadow: none !important;
  font-family: var(--av-sans) !important;
  font-size: 15px !important;
  line-height: 1.65 !important;
}

/* User bubble: right, gradient */
.message-row.user-row .message.user {
  background: var(--av-grad) !important;
  color: #ffffff !important;
  border-radius: 20px 20px 6px 20px !important;
  padding: 11px 16px !important;
  max-width: 78% !important;
  box-shadow: 0 10px 24px -14px var(--av-purple) !important;
}
.message-row.user-row .message.user .message,
.message-row.user-row .message.user * {
  background: transparent !important;
  color: #ffffff !important;
  padding: 0 !important;
}

/* Bot bubble: left, soft surface, with an avatar */
.message-row.bot-row { position: relative; padding-left: 44px !important; }

.message-row.bot-row::before {
  content: "AV";
  position: absolute;
  left: 0;
  top: 2px;
  width: 32px;
  height: 32px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  background: var(--av-grad);
  color: #ffffff;
  font-family: var(--av-display);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.02em;
}

.message-row.bot-row .message.bot {
  background: var(--av-surface-2) !important;
  color: var(--av-text-2) !important;
  border: 1px solid var(--av-border) !important;
  border-radius: 6px 20px 20px 20px !important;
  padding: 14px 18px !important;
  max-width: 88% !important;
}
.message-row.bot-row .message.bot .message {
  background: transparent !important;
  border: none !important;
  padding: 0 !important;
}

/* Markdown inside messages */
.message-row .prose,
.message-row .md { font-size: 15px !important; line-height: 1.65 !important; color: inherit !important; }

.message-row .prose p { margin: 0 0 10px !important; font-size: 15px !important; color: inherit !important; }
.message-row .prose p:last-child { margin-bottom: 0 !important; }

.message-row.bot-row .prose h1,
.message-row.bot-row .prose h2,
.message-row.bot-row .prose h3,
.message-row.bot-row .prose h4 {
  font-family: var(--av-display) !important;
  color: var(--av-text) !important;
  font-weight: 700 !important;
  letter-spacing: -0.01em !important;
  margin: 14px 0 6px !important;
  border: none !important;
  padding: 0 !important;
}
.message-row.bot-row .prose h1 { font-size: 19px !important; }
.message-row.bot-row .prose h2 { font-size: 17px !important; }
.message-row.bot-row .prose h3,
.message-row.bot-row .prose h4 { font-size: 15.5px !important; }
.message-row.bot-row .prose > :first-child { margin-top: 0 !important; }

.message-row.bot-row .prose strong { color: var(--av-text) !important; font-weight: 650 !important; }

.message-row.bot-row .prose ul,
.message-row.bot-row .prose ol { margin: 6px 0 10px !important; padding-left: 20px !important; }
.message-row.bot-row .prose li { margin: 4px 0 !important; padding-left: 2px; }
.message-row.bot-row .prose li::marker { color: var(--av-purple); }

.message-row .prose a {
  color: var(--av-blue) !important;
  text-decoration: underline !important;
  text-decoration-color: color-mix(in srgb, var(--av-blue) 40%, transparent) !important;
  text-underline-offset: 3px;
  font-weight: 500;
}
.message-row .prose a:hover { text-decoration-color: var(--av-blue) !important; }

.message-row .prose code {
  background: var(--av-surface-solid) !important;
  border: 1px solid var(--av-border) !important;
  border-radius: 6px !important;
  padding: 1px 6px !important;
  font-size: 0.88em !important;
}

.message-row .prose table {
  border-collapse: collapse !important;
  font-size: 14px !important;
  margin: 8px 0 !important;
}
.message-row .prose th,
.message-row .prose td {
  border: 1px solid var(--av-border-strong) !important;
  padding: 6px 10px !important;
}

/* Per-message buttons (copy / retry / undo): quiet until hovered */
.message-buttons,
.message-buttons .icon-button-wrapper {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
}
.message-buttons-left { margin-left: 44px !important; }
.message-buttons { opacity: 0.55; transition: opacity 0.15s; }
.message-buttons:hover { opacity: 1; }

.gradio-container .icon-button {
  color: var(--av-muted) !important;
  background: transparent !important;
  border: none !important;
  border-radius: 8px !important;
}
.gradio-container .icon-button:hover {
  color: var(--av-text) !important;
  background: var(--av-surface-2) !important;
}

/* Thinking indicator */
.message-row .pending,
.message-row.bot-row .message.pending {
  background: var(--av-surface-2) !important;
  border: 1px solid var(--av-border) !important;
  border-radius: 6px 20px 20px 20px !important;
}
.gradio-container .dot-flashing,
.gradio-container .dot-flashing::before,
.gradio-container .dot-flashing::after {
  background-color: var(--av-purple) !important;
  color: var(--av-purple) !important;
}

/* =====================================================================
   Empty state: greeting + suggested questions
   ===================================================================== */
.placeholder-content {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  height: 100%;
  padding: 8px 4px !important;
}

.placeholder-content::before {
  content: "Hi, I'm Aviv's AI chatbot";
  font-family: var(--av-display);
  font-size: 26px;
  font-weight: 700;
  letter-spacing: -0.02em;
  background-image: var(--av-grad);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  margin-bottom: 6px;
  text-align: center;
}

.placeholder-content::after {
  content: "Ask me about my experience, projects, skills, or how to get in touch.";
  order: 1;
  font-size: 14.5px;
  color: var(--av-muted);
  text-align: center;
  margin: 0 0 24px;
  max-width: 420px;
  line-height: 1.55;
}

.placeholder-content .examples {
  order: 2;
  display: grid !important;
  grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
  gap: 10px !important;
  width: 100%;
  max-width: 600px;
  margin: 0 !important;
  padding: 0 !important;
  background: transparent !important;
}

.placeholder-content .example {
  position: relative;
  display: flex !important;
  align-items: center !important;
  min-height: 56px !important;
  padding: 14px 40px 14px 16px !important;
  margin: 0 !important;
  background: var(--av-surface-solid) !important;
  border: 1px solid var(--av-border) !important;
  border-radius: 14px !important;
  box-shadow: none !important;
  color: var(--av-text-2) !important;
  font-family: var(--av-sans) !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  letter-spacing: 0 !important;
  text-transform: none !important;
  text-align: left !important;
  cursor: pointer !important;
  transition: border-color 0.15s, transform 0.15s, box-shadow 0.15s, color 0.15s !important;
}

.placeholder-content .example::after {
  content: "→";
  position: absolute;
  right: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: var(--av-muted);
  transition: transform 0.15s, color 0.15s;
}

.placeholder-content .example:hover {
  border-color: color-mix(in srgb, var(--av-purple) 55%, transparent) !important;
  color: var(--av-text) !important;
  transform: translateY(-2px);
  box-shadow: var(--av-shadow) !important;
}
.placeholder-content .example:hover::after { color: var(--av-purple); transform: translate(3px, -50%); }

.placeholder-content .example * {
  background: transparent !important;
  color: inherit !important;
  font: inherit !important;
}

/* =====================================================================
   Composer
   ===================================================================== */
main.contain > .column > .column > .gr-group {
  padding: 12px 20px 20px !important;
  border: none !important;
  border-radius: 0 !important;
}

main.contain > .column > .column > .gr-group .block,
main.contain > .column > .column > .gr-group .form,
main.contain > .column > .column > .gr-group label {
  border: none !important;
  padding: 0 !important;
  background: transparent !important;
}

.gradio-container .input-container {
  display: flex !important;
  align-items: flex-end !important;
  gap: 8px !important;
  padding: 7px 7px 7px 18px !important;
  background: var(--av-surface-solid) !important;
  border: 1px solid var(--av-border-strong) !important;
  border-radius: 18px !important;
  box-shadow: var(--av-shadow) !important;
  transition: border-color 0.15s, box-shadow 0.15s !important;
}

.gradio-container .input-container:focus-within {
  border-color: var(--av-purple) !important;
  box-shadow: 0 0 0 4px color-mix(in srgb, var(--av-purple) 16%, transparent), var(--av-shadow) !important;
}

.gradio-container textarea {
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  outline: none !important;
  color: var(--av-text) !important;
  font-family: var(--av-sans) !important;
  font-size: 15px !important;
  line-height: 1.5 !important;
  padding: 9px 0 !important;
  min-height: 0 !important;
  resize: none !important;
}
.gradio-container textarea::placeholder { color: var(--av-muted) !important; opacity: 1 !important; }

.gradio-container .submit-button,
.gradio-container .stop-button {
  flex: 0 0 auto !important;
  width: 42px !important;
  height: 42px !important;
  min-width: 42px !important;
  min-height: 0 !important;
  padding: 0 !important;
  border: none !important;
  border-radius: 13px !important;
  background: var(--av-grad) !important;
  color: #ffffff !important;
  display: grid !important;
  place-items: center !important;
  box-shadow: 0 8px 18px -8px var(--av-purple) !important;
  cursor: pointer;
  transition: transform 0.12s, filter 0.15s, opacity 0.15s !important;
}
.gradio-container .submit-button:hover { transform: translateY(-1px); filter: brightness(1.08); }
.gradio-container .submit-button:disabled { opacity: 0.45; transform: none; cursor: default; }
.gradio-container .submit-button svg,
.gradio-container .stop-button svg {
  width: 18px !important;
  height: 18px !important;
  color: #ffffff !important;
  fill: currentColor !important;
  stroke: currentColor !important;
}

/* =====================================================================
   Profile panel (built by the JS below)
   ===================================================================== */
.av-profile {
  display: flex;
  flex-direction: column;
  gap: 18px;
  padding: 28px 26px;
  background: var(--av-surface);
  border: 1px solid var(--av-border);
  border-radius: var(--av-radius);
  box-shadow: var(--av-shadow-lg);
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  color: var(--av-text);
  font-family: var(--av-sans);
  animation: av-rise 0.5s ease both;
}

.av-id { display: flex; align-items: center; gap: 16px; }

.av-avatar {
  position: relative;
  flex: 0 0 auto;
  width: 68px;
  height: 68px;
  border-radius: 50%;
  padding: 3px;
  background: conic-gradient(from 210deg, #3f6bff, #8b5cf6, #ecad0a, #3f6bff);
}
.av-avatar span {
  width: 100%;
  height: 100%;
  border-radius: 50%;
  display: grid;
  place-items: center;
  background: var(--av-surface-solid);
  font-family: var(--av-display);
  font-size: 22px;
  font-weight: 800;
  letter-spacing: -0.02em;
  color: var(--av-text);
}

.av-name {
  margin: 0;
  font-family: var(--av-display);
  font-size: 24px;
  font-weight: 800;
  letter-spacing: -0.025em;
  line-height: 1.15;
  color: var(--av-text);
}
.av-role { margin: 3px 0 0; font-size: 14px; font-weight: 600; color: var(--av-text-2); }
.av-tagline {
  margin: 2px 0 0;
  font-size: 12.5px;
  font-weight: 600;
  background-image: var(--av-grad);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

.av-location {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: var(--av-muted);
}
.av-location svg { width: 14px; height: 14px; }

.av-bio { margin: 0; font-size: 14px; line-height: 1.6; color: var(--av-text-2); }

.av-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
}
.av-stat {
  padding: 12px 10px;
  border-radius: 14px;
  background: var(--av-surface-2);
  border: 1px solid var(--av-border);
  text-align: center;
}
.av-stat b {
  display: block;
  font-family: var(--av-display);
  font-size: 20px;
  font-weight: 800;
  letter-spacing: -0.02em;
  color: var(--av-text);
}
.av-stat small {
  display: block;
  margin-top: 2px;
  font-size: 11px;
  line-height: 1.3;
  color: var(--av-muted);
}

.av-section-title {
  margin: 0 0 10px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--av-muted);
}

.av-highlights { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }
.av-highlights li {
  position: relative;
  padding-left: 18px;
  font-size: 13.5px;
  line-height: 1.5;
  color: var(--av-text-2);
}
.av-highlights li::before {
  content: "";
  position: absolute;
  left: 0;
  top: 8px;
  width: 7px;
  height: 7px;
  border-radius: 2px;
  background: var(--av-grad);
  transform: rotate(45deg);
}

.av-skills { display: flex; flex-wrap: wrap; gap: 6px; }
.av-skill {
  padding: 5px 10px;
  border-radius: 999px;
  background: var(--av-surface-2);
  border: 1px solid var(--av-border);
  font-size: 12px;
  font-weight: 500;
  color: var(--av-text-2);
}

.av-actions { display: flex; gap: 8px; }
.av-btn {
  flex: 1;
  white-space: nowrap;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  height: 42px;
  padding: 0 14px;
  border-radius: 12px;
  font-family: var(--av-sans);
  font-size: 14px;
  font-weight: 600;
  text-decoration: none !important;
  cursor: pointer;
  transition: transform 0.12s, filter 0.15s, border-color 0.15s, background 0.15s;
}
.av-btn svg { width: 16px; height: 16px; }
.av-btn-primary {
  border: none;
  background: var(--av-grad);
  color: #ffffff !important;
  box-shadow: 0 10px 22px -12px var(--av-purple);
}
.av-btn-primary:hover { transform: translateY(-1px); filter: brightness(1.08); }
.av-btn-ghost {
  border: 1px solid var(--av-border-strong);
  background: var(--av-surface-solid);
  color: var(--av-text) !important;
}
.av-btn-ghost:hover { border-color: var(--av-blue); transform: translateY(-1px); }

@keyframes av-rise {
  from { opacity: 0; transform: translateY(8px); }
  to   { opacity: 1; transform: none; }
}

/* =====================================================================
   Scrollbar
   ===================================================================== */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb {
  background: var(--av-border-strong);
  border-radius: 10px;
  border: 3px solid transparent;
  background-clip: padding-box;
}

"""

# Responsive rules. Gradio rewrites selectors inside @media blocks of the custom CSS so
# they never match; the JS adds these as a plain <style> instead. "P" is replaced by a
# prefix that outranks Gradio's own scoped rules regardless of the Gradio version.
_RESPONSIVE_TEMPLATE = """
@media (max-width: 980px) {
  P main.contain > .column.av-layout { grid-template-columns: minmax(0, 1fr) !important; gap: 18px !important; }
  P main.contain > .column > .column { position: relative !important; top: 0 !important; }
  P .av-profile { padding: 22px 20px !important; gap: 14px !important; }
  P .av-highlights-wrap { display: none !important; }
}

@media (max-width: 640px) {
  .gradio-container.gradio-container.gradio-container { padding: 16px 12px 28px !important; }
  P .av-bio, P .av-skills-wrap { display: none !important; }
  P .av-name { font-size: 21px !important; }
  P .av-avatar { width: 58px !important; height: 58px !important; }
  P .av-btn { font-size: 13.5px !important; padding: 0 10px !important; }
  P main.contain > .column > .column > .block.flex { height: 62vh !important; min-height: 380px !important; }
  P .bubble-wrap { padding: 14px 14px 6px !important; }
  P .placeholder-content .examples { grid-template-columns: minmax(0, 1fr) !important; }
  P .placeholder-content .example { min-height: 48px !important; }
  P .placeholder-content::before { font-size: 22px !important; }
  P .message-row.bot-row { padding-left: 0 !important; }
  P .message-row.bot-row::before { display: none !important; }
  P .message-buttons-left { margin-left: 0 !important; }
  P .message-row.user-row .message.user,
  P .message-row.bot-row .message.bot { max-width: 92% !important; }
  P main.contain > .column > .column > .block:nth-child(1) { padding: 18px 18px 0 !important; }
  P main.contain > .column > .column > .block:nth-child(2) { padding: 0 18px 14px 66px !important; }
  P .top-panel { display: none !important; }
  P main.contain > .column > .column > .gr-group { padding: 10px 12px 14px !important; }
}
"""
RESPONSIVE_CSS = _RESPONSIVE_TEMPLATE.replace("P ", ".gradio-container.gradio-container.gradio-container ")


_JS_TEMPLATE = """
() => {
  const PROFILE = __PROFILE__;
  document.title = PROFILE.name + ' · AI Career chatbot';
  const PLACEHOLDER = 'Ask about my experience, projects or skills…';

  // Web fonts
  if (!document.querySelector('link[data-av-fonts]')) {
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.dataset.avFonts = '1';
    link.href = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap';
    document.head.appendChild(link);
  }

  if (!document.querySelector('style[data-av-responsive]')) {
    const st = document.createElement('style');
    st.dataset.avResponsive = '1';
    st.textContent = __RESPONSIVE__;
    document.head.appendChild(st);
  }

  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  const ICONS = {
    pin: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    linkedin: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.05c.53-1 1.84-2.05 3.78-2.05 4.04 0 4.79 2.66 4.79 6.12V21h-4v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.96 1.33-1.96 2.7V21h-4z"/></svg>',
    chat: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>',
  };

  const buildProfile = () => {
    const html =
      '<div class="av-id">' +
        '<div class="av-avatar"><span>' + esc(PROFILE.initials) + '</span></div>' +
        '<div>' +
          '<h2 class="av-name">' + esc(PROFILE.name) + '</h2>' +
          '<p class="av-role">' + esc(PROFILE.role) + '</p>' +
          '<p class="av-tagline">' + esc(PROFILE.tagline) + '</p>' +
        '</div>' +
      '</div>' +
      '<div class="av-location">' + ICONS.pin + esc(PROFILE.location) + '</div>' +
      '<div class="av-actions">' +
        '<button type="button" class="av-btn av-btn-primary" data-av-contact>' + ICONS.chat + 'Get in touch</button>' +
        PROFILE.links.map((l) =>
          '<a class="av-btn av-btn-ghost" href="' + esc(l.href) + '" target="_blank" rel="noopener">' +
          (/linkedin/i.test(l.label) ? ICONS.linkedin : '') + esc(l.label) + '</a>').join('') +
      '</div>' +
      '<p class="av-bio">' + esc(PROFILE.bio) + '</p>' +
      '<div class="av-stats">' + PROFILE.stats.map((s) =>
        '<div class="av-stat"><b>' + esc(s.value) + '</b><small>' + esc(s.label) + '</small></div>').join('') +
      '</div>' +
      '<div class="av-highlights-wrap"><p class="av-section-title">Highlights</p><ul class="av-highlights">' +
        PROFILE.highlights.map((h) => '<li>' + esc(h) + '</li>').join('') +
      '</ul></div>' +
      '<div class="av-skills-wrap"><p class="av-section-title">Skills</p><div class="av-skills">' +
        PROFILE.skills.map((s) => '<span class="av-skill">' + esc(s) + '</span>').join('') +
      '</div></div>' +
      '';
    const aside = document.createElement('aside');
    aside.className = 'av-profile';
    aside.setAttribute('aria-label', 'Profile');
    aside.innerHTML = html;
    return aside;
  };

  // Put a question in the message box, as if the visitor typed it.
  const ask = (text) => {
    const areas = document.querySelectorAll('textarea');
    const area = areas[areas.length - 1];
    if (!area) return;
    const setter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;
    setter.call(area, text);
    area.dispatchEvent(new Event('input', { bubbles: true }));
    area.focus();
  };

  const mountProfile = () => {
    if (document.querySelector('.av-profile')) return true;
    const outer = document.querySelector('main.contain > .column');
    if (!outer || !outer.querySelector(':scope > .column')) return false;
    const aside = buildProfile();
    aside.querySelector('[data-av-contact]').addEventListener('click', () => ask(PROFILE.contact_prompt));
    outer.insertBefore(aside, outer.firstChild);
    outer.classList.add('av-layout');
    return true;
  };

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => {
    mountProfile();
    document.querySelectorAll('textarea').forEach((area) => {
      watchTextarea(area);
      if (area.placeholder !== PLACEHOLDER) area.placeholder = PLACEHOLDER;
    });
  };

  scan();
  setTimeout(() => { scan(); focusInput(); }, 300);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""

JS = _JS_TEMPLATE.replace("__PROFILE__", json.dumps(PROFILE)).replace(
    "__RESPONSIVE__", json.dumps(RESPONSIVE_CSS)
)
