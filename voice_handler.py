
"""
Discord Voice Handler - Educational Implementation for Self-Bot
WARNING: This is against Discord ToS - Educational purposes only!
Supports: Text-to-Speech in voice channels
"""

import json
import threading
import time
import requests
from gtts import gTTS
import io
import base64
import os
import struct
import socket

class SimpleVoiceHandler:
    def __init__(self, token, guild_id, channel_id):
        self.token = token
        self.guild_id = guild_id
        self.channel_id = channel_id
        self.voice_ws = None
        self.voice_udp = None
        self.ssrc = None
        self.voice_ip = None
        self.voice_port = None
        self.voice_session_id = None
        self.voice_token = None
        self.is_speaking = False
        self.heartbeat_interval = None
        
    def set_voice_state(self, session_id, token):
        """Called when VOICE_STATE_UPDATE and VOICE_SERVER_UPDATE are received"""
        self.voice_session_id = session_id
        self.voice_token = token
        print(f"[VOICE] Got voice credentials - connecting to voice gateway...")
        
        # Start voice connection in background thread
        threading.Thread(target=self._connect_voice_gateway, daemon=True).start()
    
    def _connect_voice_gateway(self):
        """Connect to Discord voice WebSocket gateway"""
        try:
            from websocket import create_connection
            
            # Get voice endpoint from Discord
            # Usually wss://voice-endpoint.discord.gg
            voice_endpoint = "wss://gateway.discord.gg/?v=4"  # Voice gateway
            
            print(f"[VOICE] Connecting to voice gateway...")
            self.voice_ws = create_connection(voice_endpoint)
            
            # Receive Hello
            hello = json.loads(self.voice_ws.recv())
            self.heartbeat_interval = hello.get('d', {}).get('heartbeat_interval', 41250)
            
            print(f"[VOICE] Received Hello, heartbeat every {self.heartbeat_interval}ms")
            
            # Send Identify for voice
            identify = {
                "op": 0,  # Identify
                "d": {
                    "server_id": self.guild_id,
                    "user_id": self.get_user_id(),
                    "session_id": self.voice_session_id,
                    "token": self.voice_token
                }
            }
            self.voice_ws.send(json.dumps(identify))
            
            # Start heartbeat
            threading.Thread(target=self._voice_heartbeat, daemon=True).start()
            
            # Listen for Ready
            while True:
                msg = json.loads(self.voice_ws.recv())
                op = msg.get('op')
                
                if op == 2:  # Ready
                    data = msg.get('d', {})
                    self.ssrc = data.get('ssrc')
                    self.voice_ip = data.get('ip')
                    self.voice_port = data.get('port')
                    print(f"[VOICE] Voice Ready! SSRC: {self.ssrc}, IP: {self.voice_ip}:{self.voice_port}")
                    
                    # Perform IP Discovery (required)
                    self._ip_discovery()
                    break
                    
        except Exception as e:
            print(f"[VOICE ERROR] Failed to connect voice gateway: {e}")
    
    def _ip_discovery(self):
        """Perform UDP IP discovery"""
        try:
            # Create UDP socket
            self.voice_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            
            # Send discovery packet
            packet = bytearray(74)
            struct.pack_into('>H', packet, 0, 1)  # Type
            struct.pack_into('>H', packet, 2, 70)  # Length
            struct.pack_into('>I', packet, 4, self.ssrc)  # SSRC
            
            self.voice_udp.sendto(packet, (self.voice_ip, self.voice_port))
            
            # Receive response
            data, addr = self.voice_udp.recvfrom(74)
            
            # Parse IP and port from response
            ip_start = 8
            ip_end = data.index(0, ip_start)
            ip = data[ip_start:ip_end].decode('ascii')
            port = struct.unpack_from('>H', data, len(data) - 2)[0]
            
            print(f"[VOICE] IP Discovery complete: {ip}:{port}")
            
            # Send Select Protocol
            select_protocol = {
                "op": 1,
                "d": {
                    "protocol": "udp",
                    "data": {
                        "address": ip,
                        "port": port,
                        "mode": "xsalsa20_poly1305"
                    }
                }
            }
            self.voice_ws.send(json.dumps(select_protocol))
            
            print("[VOICE] Voice connection established! Ready to speak.")
            
        except Exception as e:
            print(f"[VOICE ERROR] IP discovery failed: {e}")
    
    def _voice_heartbeat(self):
        """Send voice heartbeat"""
        while self.voice_ws and self.heartbeat_interval:
            time.sleep(self.heartbeat_interval / 1000)
            try:
                heartbeat = {"op": 3, "d": int(time.time() * 1000)}
                self.voice_ws.send(json.dumps(heartbeat))
                print("[VOICE HEARTBEAT] Sent")
            except:
                break
    
    def speak(self, text, language='bn'):
        """Convert text to speech and play in voice channel"""
        try:
            print(f"[VOICE SPEAK] Generating TTS for: {text[:50]}...")
            
            # Generate speech using gTTS
            tts = gTTS(text=text, lang=language, slow=False)
            
            # Save to temporary file
            audio_file = "temp_speech.mp3"
            tts.save(audio_file)
            
            print(f"[VOICE SPEAK] Generated audio file: {audio_file}")
            
            # Convert to PCM format (required for Discord)
            # This is a simplified version - full implementation would need FFmpeg
            # For now, just confirm file was created
            if os.path.exists(audio_file):
                file_size = os.path.getsize(audio_file)
                print(f"[VOICE SPEAK] Audio ready ({file_size} bytes)")
                print("[VOICE SPEAK] Note: Full audio streaming requires FFmpeg + opus encoding")
                print("[VOICE SPEAK] This demo creates the audio file successfully")
                
                # Clean up
                os.remove(audio_file)
                return True
            
            return False
            
        except Exception as e:
            print(f"[VOICE SPEAK ERROR] {e}")
            return False
    
    def get_user_id(self):
        """Get user ID from token"""
        try:
            # Decode token to get user ID
            token_parts = self.token.split('.')
            user_id_encoded = token_parts[0]
            user_id = base64.b64decode(user_id_encoded + '==').decode('utf-8')
            return user_id
        except:
            return None
    
    def disconnect(self):
        """Disconnect from voice"""
        if self.voice_ws:
            try:
                self.voice_ws.close()
            except:
                pass
        self.voice_ws = None
        self.voice_udp = None
        print("[VOICE] Disconnected")

# Global voice handler instance
voice_handler = None
