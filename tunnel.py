#!/usr/bin/env python3
"""
Simple script to expose the local FastAPI server via ngrok tunnel.
"""
from pyngrok import ngrok

# Open tunnel to port 8000
public_url = ngrok.connect(8000, "http")
print(f"\n{'='*60}")
print(f"🚀 Tunnel is live!")
print(f"Public URL: {public_url}")
print(f"{'='*60}\n")
print("Keep this terminal open while using the tunnel.")
print("Press Ctrl+C to close.\n")

# Block to keep tunnel open
ngrok_process = ngrok.get_ngrok_process()
ngrok_process.proc.wait()
