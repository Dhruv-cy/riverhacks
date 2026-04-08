import gradio as gr
import random
from datetime import datetime

# --- Mock Data & Logic ---
def get_defense_response(message):
    msg = message.lower()
    timestamp = datetime.now().strftime("%H:%M:%S")
    
    if "ddos" in msg or "traffic" in msg:
        res = "🌊 **DDoS Response:** Activate Cloudflare, rate-limit endpoints, and enable geo-blocking."
    elif "ransomware" in msg or "encrypt" in msg:
        res = "🔴 **Ransomware Alert:** Isolate infected hosts immediately. Do NOT pay ransom. Restore from offline backups."
    elif "brute force" in msg or "ssh" in msg:
        res = "🛡️ **SSH Protection:** Block source IPs via fail2ban and enforce MFA for all admin accounts."
    elif "lockdown" in msg:
        res = "🚨 **SYSTEM LOCKDOWN:** All external traffic blocked. Network segmentation active. SOC alerted."
    else:
        res = "✅ **Analysis Complete:** No immediate high-risk indicators found. Monitoring traffic..."
    
    return f"[{timestamp}] {res}"

def simulate_attack():
    attacks = ["Ransomware detected!", "DDoS spike: 500%", "SSH Brute Force", "SQL Injection attempt"]
    return random.choice(attacks)

# --- Gradio UI Layout ---
# Theme moved to launch(), so we start Blocks simply
with gr.Blocks() as demo:
    gr.Markdown("# 🌊 riverhacks.com · AI Cyber Defense")
    
    with gr.Row():
        # Left Column: Chat & Input
        with gr.Column(scale=2):
            # Removed 'type="messages"' to fix the latest error
            chatbot = gr.Chatbot(label="Incident Command Center", height=500, )
            msg_input = gr.Textbox(placeholder="Describe the attack or paste logs...", label="Direct Input")
            
            with gr.Row():
                send_btn = gr.Button("🚀 Send Analysis", variant="primary")
                sim_btn = gr.Button("🎮 Simulate Attack")
                clear_btn = gr.ClearButton([msg_input, chatbot], value="🗑️ Clear Console")

        # Right Column: Monitoring & Tools
        with gr.Column(scale=1):
            with gr.Group():
                gr.Markdown("### 📊 Threat Status")
                threat_level = gr.Slider(0, 100, value=42, label="Threat Index")
                status_box = gr.Label(value={"Operational": 1.0}, label="System Health")
            
            with gr.Group():
                gr.Markdown("### 🚨 Emergency Actions")
                lockdown_btn = gr.Button("EMERGENCY LOCKDOWN", variant="stop")
                forensics_btn = gr.Button("🔍 Run Deep Forensics")
            
            gr.Markdown("---")
            gr.Image(value="https://cdn-icons-png.flaticon.com/512/2082/2082805.png", 
                     label="Node Map", height=150)

    # --- Interaction Logic ---
    def chat_logic(user_input, history):
        bot_res = get_defense_response(user_input)
        history.append({"role": "user", "content": user_input})
        history.append({"role": "assistant", "content": bot_res})
        return "", history, random.randint(20, 90)

    def trigger_lockdown(history):
        res = get_defense_response("lockdown")
        history.append({"role": "assistant", "content": res})
        return history, 100

    send_btn.click(chat_logic, [msg_input, chatbot], [msg_input, chatbot, threat_level])
    sim_btn.click(lambda: random.choice(["DDoS", "Ransomware", "SSH Scan"]), None, msg_input)
    lockdown_btn.click(trigger_lockdown, [chatbot], [chatbot, threat_level])

if __name__ == "__main__":
    demo.launch(share=True)