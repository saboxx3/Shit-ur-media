"""
SHIT UR MEDIA - Python Server
FFmpeg ile video isleyen basit bir HTTP sunucusu
EXTREME MODE destegi ile!
"""

import os
import json
import uuid
import subprocess
import random
from http.server import HTTPServer, SimpleHTTPRequestHandler

# Dosya yollari
UPLOAD_DIR = os.path.join(os.path.dirname(__file__), 'uploads')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'output')

# Klasorleri olustur
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


class MemeHandler(SimpleHTTPRequestHandler):
    """Video isleme icin HTTP handler"""
    
    def do_POST(self):
        if self.path == '/process':
            self.handle_process()
        else:
            self.send_error(404, 'Not Found')
    
    def handle_process(self):
        """Video isleme endpoint'i"""
        try:
            # Content-Type'i parse et
            content_type = self.headers.get('Content-Type', '')
            
            if 'multipart/form-data' not in content_type:
                self.send_json_error('Invalid content type')
                return
            
            # Boundary'yi bul
            boundary = content_type.split('boundary=')[1].encode()
            
            # Body'yi oku
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            
            # Multipart parse et
            parts = body.split(b'--' + boundary)
            
            video_data = None
            video_filename = None
            settings = {}
            
            for part in parts:
                if b'name="video"' in part:
                    # Video dosyasi
                    header_end = part.find(b'\r\n\r\n')
                    if header_end != -1:
                        header = part[:header_end].decode('utf-8', errors='ignore')
                        video_data = part[header_end + 4:]
                        # Sondaki CRLF'i temizle
                        if video_data.endswith(b'\r\n'):
                            video_data = video_data[:-2]
                        
                        # Filename'i bul
                        if 'filename="' in header:
                            start = header.find('filename="') + 10
                            end = header.find('"', start)
                            video_filename = header[start:end]
                
                elif b'name="settings"' in part:
                    # Ayarlar
                    header_end = part.find(b'\r\n\r\n')
                    if header_end != -1:
                        settings_str = part[header_end + 4:].decode('utf-8').strip()
                        if settings_str.endswith('\r\n--'):
                            settings_str = settings_str[:-4]
                        try:
                            settings = json.loads(settings_str)
                        except:
                            pass
            
            if not video_data or not video_filename:
                self.send_json_error('Video dosyasi bulunamadi')
                return
            
            # Benzersiz ID olustur
            file_id = str(uuid.uuid4())[:8]
            
            # Giris dosyasini kaydet
            input_ext = os.path.splitext(video_filename)[1] or '.mp4'
            input_path = os.path.join(UPLOAD_DIR, f'{file_id}_input{input_ext}')
            output_path = os.path.join(OUTPUT_DIR, f'{file_id}_meme.mp4')
            
            with open(input_path, 'wb') as f:
                f.write(video_data)
            
            # Ayarlari al
            mode = settings.get('mode', 'normal')
            fps = int(settings.get('fps', 15))
            resolution = int(settings.get('resolution', 50))
            bitrate = int(settings.get('bitrate', 200))
            audio_bitrate = int(settings.get('audioBitrate', 32))
            deep_fry = settings.get('deepFry', True)
            
            # Extreme mode ayarlari
            bass_boost = settings.get('bassBoost', False)
            earrape = settings.get('earrape', False)
            speed_change = settings.get('speedChange', False)
            chaos_level = int(settings.get('chaosLevel', 50))
            
            print(f'Mode: {mode}, Chaos Level: {chaos_level}')
            
            # Scale filter - cift sayi olmak zorunda (libx264 gereksinimi)
            scale_factor = resolution / 100
            scale = f'scale=trunc(iw*{scale_factor}/2)*2:trunc(ih*{scale_factor}/2)*2'
            
            # Video filters
            vf_filters = [scale, f'fps={fps}']
            
            # Audio filters
            af_filters = []
            
            if mode == 'extreme':
                # EXTREME MODE - More distortion
                chaos_multiplier = chaos_level / 50  # 0.02 - 2.0 range
                
                # Extreme video effects
                if deep_fry:
                    # High contrast and saturation
                    contrast = round(1.5 + (chaos_multiplier * 0.5), 2)
                    saturation = round(2.0 + (chaos_multiplier * 1.0), 2)
                    brightness = round(0.1 + (chaos_multiplier * 0.1), 2)
                    vf_filters.append(f'eq=contrast={contrast}:saturation={saturation}:brightness={brightness}')
                
                # Add noise
                if chaos_level > 30:
                    noise_amount = min(int(10 + (chaos_multiplier * 20)), 50)
                    vf_filters.append(f'noise=c0s={noise_amount}:c1s={noise_amount}:allf=t')
                
                # Hue shift / color corruption
                if chaos_level > 50:
                    hue_shift = random.randint(-30, 30)
                    vf_filters.append(f'hue=h={hue_shift}')
                
                # Color reduction effect (instead of pp=al which is not available)
                if chaos_level > 70:
                    # Use curves for a harsh color effect
                    vf_filters.append('curves=vintage')
                
                # Earrape (audio distortion) - simplified
                if earrape:
                    volume_boost = round(3.0 + (chaos_multiplier * 2.0), 2)
                    af_filters.append(f'volume={volume_boost}')
                    af_filters.append('acompressor=threshold=0.1:ratio=20:attack=5:release=50')
                
                # Bass Boost - simplified (removed unsupported filters)
                if bass_boost:
                    af_filters.append('equalizer=f=100:t=h:width=200:g=10')
                
                # Speed change
                if speed_change:
                    speed = random.choice([0.75, 0.8, 1.2, 1.25, 1.5])
                    pts_value = round(1/speed, 4)
                    vf_filters.append(f'setpts={pts_value}*PTS')
                    af_filters.append(f'atempo={speed}')
                
            else:
                # Normal mode
                if deep_fry:
                    vf_filters.append('eq=contrast=1.5:saturation=2.0:brightness=0.1')
            
            vf = ','.join(vf_filters)
            af = ','.join(af_filters) if af_filters else None
            
            # FFmpeg komutu olustur
            cmd_with_audio = ['ffmpeg', '-y', '-i', input_path, '-vf', vf]
            
            if af:
                cmd_with_audio.extend(['-af', af])
            
            cmd_with_audio.extend([
                '-b:v', f'{bitrate}k',
                '-b:a', f'{audio_bitrate}k',
                '-c:v', 'libx264',
                '-preset', 'ultrafast',
                '-pix_fmt', 'yuv420p',
                '-c:a', 'aac',
                '-strict', 'experimental',
                output_path
            ])
            
            # Sessiz komut
            cmd_silent = ['ffmpeg', '-y', '-i', input_path, '-vf', vf]
            cmd_silent.extend([
                '-b:v', f'{bitrate}k',
                '-c:v', 'libx264',
                '-preset', 'ultrafast',
                '-pix_fmt', 'yuv420p',
                '-an',
                output_path
            ])
            
            print(f'FFmpeg command: {" ".join(cmd_with_audio)}')
            
            # Try with audio first
            result = subprocess.run(
                cmd_with_audio,
                capture_output=True,
                text=True
            )
            
            # If audio fails, try without audio
            if result.returncode != 0:
                print(f'Audio processing failed, trying without audio...')
                print(f'Error: {result.stderr[-500:] if result.stderr else "Unknown"}')
                result = subprocess.run(
                    cmd_silent,
                    capture_output=True,
                    text=True
                )
            
            if result.returncode != 0:
                print(f'FFmpeg STDERR:\n{result.stderr}')
                stderr_lines = result.stderr.strip().split('\n')
                error_msg = '\n'.join(stderr_lines[-5:]) if len(stderr_lines) > 5 else result.stderr
                self.send_json_error(f'FFmpeg error: {error_msg[-500:]}')
                return
            
            # Delete input file
            try:
                os.remove(input_path)
            except:
                pass
            
            # Success response
            self.send_json_response({
                'success': True,
                'outputUrl': f'/output/{file_id}_meme.mp4',
                'mode': mode
            })
            
        except Exception as e:
            print(f'Error: {e}')
            import traceback
            traceback.print_exc()
            self.send_json_error(str(e))
    
    def send_json_response(self, data):
        """Send JSON response"""
        response = json.dumps(data).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', len(response))
        self.end_headers()
        self.wfile.write(response)
    
    def send_json_error(self, message):
        """Send JSON error response"""
        self.send_json_response({
            'success': False,
            'error': message
        })


def run_server(port=8080):
    """Start the server"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, MemeHandler)
    print(f'''
============================================================
              SHIT UR MEDIA                 
                                                          
   Server started: http://localhost:{port}              
                                                          
   Normal Mode + EXTREME MODE support!                      
   Press Ctrl+C to stop                                  
============================================================
''')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nShutting down server...')
        httpd.shutdown()


if __name__ == '__main__':
    run_server()
