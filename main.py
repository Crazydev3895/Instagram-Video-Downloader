import os
import re
import instaloader
from flask import Flask, render_template_string, request, jsonify, send_from_directory
from pathlib import Path
import threading
import time
import json

app = Flask(__name__)

# HTML Template with stunning animations and mobile responsiveness
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=yes">
    <title>✨ InstaVid Pro - Premium Instagram Video Downloader</title>
    <!-- Font Awesome 6 -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }

        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
            position: relative;
            overflow-x: hidden;
        }

        /* Complex animated background */
        .animated-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            overflow: hidden;
        }

        .floating-shape {
            position: absolute;
            background: rgba(255,255,255,0.1);
            border-radius: 50%;
            animation: float 20s infinite;
            pointer-events: none;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0) rotate(0deg); }
            33% { transform: translateY(-100px) rotate(120deg); }
            66% { transform: translateY(100px) rotate(240deg); }
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            position: relative;
            z-index: 10;
        }

        /* Header with complex animation */
        .header {
            text-align: center;
            padding: 40px 20px;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 30px;
            margin-bottom: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            backdrop-filter: blur(10px);
            animation: slideInDown 1s ease-out;
            position: relative;
            overflow: hidden;
        }

        .header::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: linear-gradient(
                45deg,
                transparent 30%,
                rgba(255,215,0,0.1) 50%,
                transparent 70%
            );
            animation: shine 3s infinite;
        }

        @keyframes shine {
            0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
            100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
        }

        h1 {
            font-size: clamp(28px, 6vw, 48px);
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 15px;
            font-weight: 800;
            animation: pulse 2s infinite;
        }

        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }

        .subtitle {
            color: #666;
            font-size: clamp(14px, 4vw, 18px);
            animation: fadeInUp 1s ease-out 0.5s both;
        }

        /* URL Input Section with 3D effect */
        .url-section {
            background: rgba(255, 255, 255, 0.95);
            padding: 40px;
            border-radius: 30px;
            margin-bottom: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            transform: perspective(1000px) rotateX(2deg);
            transition: transform 0.3s;
            animation: fadeInUp 1s ease-out;
        }

        .url-section:hover {
            transform: perspective(1000px) rotateX(0deg);
        }

        .input-group {
            display: flex;
            gap: 15px;
            flex-wrap: wrap;
        }

        .url-input {
            flex: 1;
            min-width: 250px;
            padding: 18px 25px;
            border: 2px solid #e0e0e0;
            border-radius: 50px;
            font-size: 16px;
            transition: all 0.3s;
            background: white;
        }

        .url-input:focus {
            border-color: #764ba2;
            box-shadow: 0 0 30px rgba(118, 75, 162, 0.3);
            outline: none;
            transform: scale(1.02);
        }

        .btn {
            padding: 18px 35px;
            border: none;
            border-radius: 50px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s;
            display: flex;
            align-items: center;
            gap: 10px;
            position: relative;
            overflow: hidden;
        }

        .btn::before {
            content: '';
            position: absolute;
            top: 50%;
            left: 50%;
            width: 0;
            height: 0;
            border-radius: 50%;
            background: rgba(255,255,255,0.3);
            transform: translate(-50%, -50%);
            transition: width 0.6s, height 0.6s;
        }

        .btn:hover::before {
            width: 300px;
            height: 300px;
        }

        .btn-primary {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }

        .btn-primary:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
        }

        /* Video Card with complex animations */
        .video-card {
            background: white;
            border-radius: 30px;
            overflow: hidden;
            box-shadow: 0 20px 60px rgba(0,0,0,0.2);
            margin-top: 30px;
            animation: cardAppear 0.8s cubic-bezier(0.68, -0.55, 0.265, 1.55);
            transform-origin: top;
        }

        @keyframes cardAppear {
            0% { transform: scaleY(0) translateY(-100px); opacity: 0; }
            100% { transform: scaleY(1) translateY(0); opacity: 1; }
        }

        .video-thumbnail-container {
            position: relative;
            cursor: pointer;
            overflow: hidden;
            aspect-ratio: 16/9;
        }

        .video-thumbnail {
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 0.5s;
        }

        .video-thumbnail-container:hover .video-thumbnail {
            transform: scale(1.1);
        }

        .play-button {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 80px;
            height: 80px;
            background: rgba(255, 255, 255, 0.9);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #764ba2;
            font-size: 30px;
            transition: all 0.3s;
            animation: pulse 2s infinite;
        }

        .video-thumbnail-container:hover .play-button {
            width: 100px;
            height: 100px;
            background: white;
        }

        .video-info {
            padding: 30px;
        }

        .video-title {
            font-size: clamp(20px, 5vw, 28px);
            font-weight: 700;
            color: #333;
            margin-bottom: 20px;
            animation: slideInRight 0.5s ease-out;
        }

        .video-meta {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 20px;
            margin-bottom: 25px;
        }

        .meta-item {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 12px;
            background: linear-gradient(135deg, #f5f7fa 0%, #f0f2f5 100%);
            border-radius: 15px;
            animation: fadeInUp 0.5s ease-out;
            transition: transform 0.3s;
        }

        .meta-item:hover {
            transform: translateY(-5px);
        }

        .meta-icon {
            width: 40px;
            height: 40px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
        }

        .video-description {
            background: #f8f9fa;
            padding: 25px;
            border-radius: 20px;
            margin-top: 20px;
            border-left: 5px solid #764ba2;
            animation: slideInUp 0.5s ease-out;
        }

        /* FAQ Section */
        .faq-section {
            background: rgba(255, 255, 255, 0.95);
            padding: 40px;
            border-radius: 30px;
            margin-top: 50px;
            margin-bottom: 30px;
        }

        .faq-title {
            font-size: 32px;
            font-weight: 700;
            color: #333;
            margin-bottom: 30px;
            text-align: center;
        }

        .faq-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 25px;
        }

        .faq-item {
            background: white;
            padding: 25px;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            transition: all 0.3s;
            animation: fadeInUp 0.5s ease-out;
        }

        .faq-item:hover {
            transform: translateY(-10px) scale(1.02);
            box-shadow: 0 20px 40px rgba(102, 126, 234, 0.3);
        }

        .faq-question {
            font-size: 18px;
            font-weight: 600;
            color: #764ba2;
            margin-bottom: 10px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        /* Footer/Credit Section */
        .credit-section {
            text-align: center;
            padding: 30px;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 30px;
            margin-top: 30px;
            animation: fadeInUp 1s ease-out;
        }

        .doctor-credit {
            font-size: 20px;
            font-weight: 600;
            color: #764ba2;
            margin-bottom: 15px;
        }

        .social-links {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin-top: 15px;
        }

        .social-link {
            width: 50px;
            height: 50px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-size: 20px;
            transition: all 0.3s;
            animation: bounce 2s infinite;
        }

        .social-link:hover {
            transform: rotate(360deg) scale(1.1);
        }

        @keyframes bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }

        /* Loading Animation */
        .loading {
            display: none;
            text-align: center;
            padding: 40px;
        }

        .spinner {
            width: 60px;
            height: 60px;
            border: 5px solid #f3f3f3;
            border-top: 5px solid #764ba2;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        /* Mobile Responsiveness */
        @media (max-width: 768px) {
            body { padding: 10px; }
            .header { padding: 30px 15px; }
            .url-section { padding: 25px; }
            .input-group { flex-direction: column; }
            .btn { width: 100%; justify-content: center; }
            .video-meta { grid-template-columns: 1fr; }
            .faq-grid { grid-template-columns: 1fr; }
        }

        /* Glassmorphism effects */
        .glass {
            background: rgba(255, 255, 255, 0.25);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.18);
        }

        /* Custom scrollbar */
        ::-webkit-scrollbar {
            width: 12px;
        }

        ::-webkit-scrollbar-track {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }

        ::-webkit-scrollbar-thumb {
            background: white;
            border-radius: 6px;
            border: 3px solid #764ba2;
        }

        .hidden {
            display: none;
        }

        .video-player {
            width: 100%;
            max-height: 70vh;
            border-radius: 15px;
        }
    </style>
</head>
<body>
    <div class="animated-bg">
        <div class="floating-shape" style="width: 300px; height: 300px; top: 10%; left: 5%; animation-delay: 0s;"></div>
        <div class="floating-shape" style="width: 200px; height: 200px; top: 50%; right: 10%; animation-delay: 2s;"></div>
        <div class="floating-shape" style="width: 150px; height: 150px; bottom: 10%; left: 20%; animation-delay: 4s;"></div>
        <div class="floating-shape" style="width: 250px; height: 250px; bottom: 30%; right: 25%; animation-delay: 6s;"></div>
    </div>

    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1><i class="fas fa-video"></i> InstaVid Pro</h1>
            <p class="subtitle">✨ Premium Instagram Video Downloader - HD Quality, No Watermark</p>
            <div style="margin-top: 20px;">
                <span style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 8px 20px; border-radius: 50px; font-size: 14px;">
                    <i class="fas fa-bolt"></i> 10K+ Videos Downloaded Today
                </span>
            </div>
        </div>

        <!-- URL Input Section -->
        <div class="url-section">
            <h2 style="margin-bottom: 25px; color: #333; font-size: 24px;">
                <i class="fas fa-link" style="color: #764ba2;"></i> Paste Instagram URL
            </h2>
            <div class="input-group">
                <input type="url" id="urlInput" class="url-input" placeholder="https://www.instagram.com/p/xxxxx/ or reel or tv" value="">
                <button class="btn btn-primary" onclick="fetchVideo()">
                    <i class="fas fa-download"></i> Get Video
                </button>
            </div>
            <div style="margin-top: 15px; color: #666; font-size: 14px;">
                <i class="fas fa-check-circle" style="color: #28a745;"></i> Supports: Posts • Reels • IGTV • Carousels
            </div>
        </div>

        <!-- Loading Animation -->
        <div id="loading" class="loading">
            <div class="spinner"></div>
            <p style="color: white; font-size: 18px;">Fetching video information...</p>
            <p style="color: rgba(255,255,255,0.8);">This may take a few seconds</p>
        </div>

        <!-- Video Display Section -->
        <div id="videoContainer" class="hidden"></div>

        <!-- FAQ Section -->
        <div class="faq-section">
            <h2 class="faq-title"><i class="fas fa-question-circle"></i> Frequently Asked Questions</h2>
            <div class="faq-grid">
                <div class="faq-item">
                    <div class="faq-question">
                        <i class="fas fa-shield-alt"></i> Is it free?
                    </div>
                    <p>Yes! 100% free. No hidden charges, no registration required.</p>
                </div>
                <div class="faq-item">
                    <div class="faq-question">
                        <i class="fas fa-clock"></i> How long does it take?
                    </div>
                    <p>Usually 2-5 seconds. HD videos may take a bit longer.</p>
                </div>
                <div class="faq-item">
                    <div class="faq-question">
                        <i class="fas fa-mobile-alt"></i> Mobile friendly?
                    </div>
                    <p>Fully responsive. Works perfectly on all devices.</p>
                </div>
                <div class="faq-item">
                    <div class="faq-question">
                        <i class="fas fa-video"></i> Video quality?
                    </div>
                    <p>Best available quality (up to 1080p) automatically.</p>
                </div>
                <div class="faq-item">
                    <div class="faq-question">
                        <i class="fas fa-lock"></i> Private profiles?
                    </div>
                    <p>Only public videos. Private accounts not supported.</p>
                </div>
                <div class="faq-item">
                    <div class="faq-question">
                        <i class="fas fa-water"></i> Watermark free?
                    </div>
                    <p>Yes, original video without any watermark.</p>
                </div>
            </div>
        </div>

        <!-- Credit Section -->
        <div class="credit-section">
            <div class="doctor-credit">
                <i class="fas fa-user-md"></i> Created by Dr. Hamza
            </div>
            <p style="color: #666; margin-bottom: 20px;">
                <i class="fas fa-heart" style="color: #ff4757;"></i> 
                Premium Instagram Video Downloader - Made with love for the community
            </p>
            <div class="social-links">
                <a href="https://t.me/Hamza3895" target="_blank" class="social-link">
                    <i class="fab fa-telegram-plane"></i>
                </a>
                <a href="#" class="social-link">
                    <i class="fab fa-instagram"></i>
                </a>
                <a href="#" class="social-link">
                    <i class="fab fa-github"></i>
                </a>
            </div>
            <p style="margin-top: 25px; color: #999; font-size: 14px;">
                © 2024 InstaVid Pro. All rights reserved. | Version 2.0
            </p>
        </div>
    </div>

    <script>
        let currentVideoData = null;

        async function fetchVideo() {
            const url = document.getElementById('urlInput').value.trim();
            if (!url) {
                alert('Please enter an Instagram URL');
                return;
            }

            // Show loading
            document.getElementById('loading').style.display = 'block';
            document.getElementById('videoContainer').classList.add('hidden');
            document.getElementById('videoContainer').innerHTML = '';

            try {
                const response = await fetch('/fetch-video', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ url: url })
                });

                const data = await response.json();
                
                if (data.success) {
                    currentVideoData = data;
                    displayVideo(data);
                } else {
                    alert('Error: ' + data.error);
                    document.getElementById('loading').style.display = 'none';
                }
            } catch (error) {
                console.error('Error:', error);
                alert('Failed to fetch video. Please try again.');
                document.getElementById('loading').style.display = 'none';
            }
        }

        function displayVideo(data) {
            const container = document.getElementById('videoContainer');
            container.classList.remove('hidden');
            
            // Format date
            const date = new Date(data.date);
            const formattedDate = date.toLocaleDateString('en-US', {
                year: 'numeric',
                month: 'long',
                day: 'numeric',
                hour: '2-digit',
                minute: '2-digit'
            });

            // Create video HTML
            container.innerHTML = `
                <div class="video-card">
                    <div class="video-thumbnail-container" onclick="playVideo('${data.video_url}')">
                        <img src="${data.thumbnail_url}" alt="Video Thumbnail" class="video-thumbnail">
                        <div class="play-button">
                            <i class="fas fa-play"></i>
                        </div>
                    </div>
                    <div class="video-info">
                        <h2 class="video-title">
                            <i class="fas fa-video" style="color: #764ba2;"></i> 
                            ${data.title || 'Instagram Video'}
                        </h2>
                        
                        <div class="video-meta">
                            <div class="meta-item">
                                <div class="meta-icon"><i class="fas fa-user"></i></div>
                                <div>
                                    <small style="color: #666;">Uploaded by</small>
                                    <div style="font-weight: 600;">@${data.owner}</div>
                                </div>
                            </div>
                            <div class="meta-item">
                                <div class="meta-icon"><i class="fas fa-calendar"></i></div>
                                <div>
                                    <small style="color: #666;">Date & Time</small>
                                    <div style="font-weight: 600;">${formattedDate}</div>
                                </div>
                            </div>
                            <div class="meta-item">
                                <div class="meta-icon"><i class="fas fa-heart"></i></div>
                                <div>
                                    <small style="color: #666;">Likes</small>
                                    <div style="font-weight: 600;">${data.likes.toLocaleString()}</div>
                                </div>
                            </div>
                            <div class="meta-item">
                                <div class="meta-icon"><i class="fas fa-eye"></i></div>
                                <div>
                                    <small style="color: #666;">Views</small>
                                    <div style="font-weight: 600;">${data.views ? data.views.toLocaleString() : 'N/A'}</div>
                                </div>
                            </div>
                        </div>

                        ${data.caption ? `
                            <div class="video-description">
                                <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 15px;">
                                    <i class="fas fa-quote-right" style="color: #764ba2; font-size: 24px;"></i>
                                    <h3 style="color: #333;">Caption</h3>
                                </div>
                                <p style="color: #555; line-height: 1.8; font-size: 16px;">
                                    ${data.caption.replace(/\n/g, '<br>')}
                                </p>
                            </div>
                        ` : ''}

                        <div style="display: flex; gap: 15px; margin-top: 25px; flex-wrap: wrap;">
                            <a href="${data.video_url}" download class="btn btn-primary" style="text-decoration: none;">
                                <i class="fas fa-download"></i> Download Video (${data.quality})
                            </a>
                            <button onclick="shareVideo()" class="btn" style="background: #25D366; color: white;">
                                <i class="fab fa-whatsapp"></i> Share
                            </button>
                        </div>
                    </div>
                </div>
            `;
            
            document.getElementById('loading').style.display = 'none';
        }

        function playVideo(videoUrl) {
            const container = document.getElementById('videoContainer');
            const videoCard = container.querySelector('.video-card');
            
            // Replace thumbnail with video player
            const thumbnailContainer = videoCard.querySelector('.video-thumbnail-container');
            thumbnailContainer.innerHTML = `
                <video controls autoplay class="video-player">
                    <source src="${videoUrl}" type="video/mp4">
                    Your browser does not support the video tag.
                </video>
            `;
        }

        function shareVideo() {
            if (currentVideoData) {
                const text = `Check out this video by @${currentVideoData.owner} on Instagram!`;
                const url = `https://wa.me/?text=${encodeURIComponent(text)}`;
                window.open(url, '_blank');
            }
        }

        // Auto-fetch if URL is provided in query params
        window.onload = function() {
            const urlParams = new URLSearchParams(window.location.search);
            const videoUrl = urlParams.get('url');
            if (videoUrl) {
                document.getElementById('urlInput').value = videoUrl;
                fetchVideo();
            }
        }

        // Enter key support
        document.getElementById('urlInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                fetchVideo();
            }
        });
    </script>
</body>
</html>
'''

# Initialize Instaloader
L = instaloader.Instaloader(
    download_videos=False,
    download_video_thumbnails=False,
    download_geotags=False,
    download_comments=False,
    save_metadata=False,
    compress_json=False
)

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/fetch-video', methods=['POST'])
def fetch_video():
    try:
        data = request.json
        url = data.get('url', '')
        
        # Extract shortcode
        shortcode = extract_shortcode(url)
        if not shortcode:
            return jsonify({'success': False, 'error': 'Invalid Instagram URL'})
        
        # Get post
        post = instaloader.Post.from_shortcode(L.context, shortcode)
        
        if not post.is_video:
            return jsonify({'success': False, 'error': 'This post is not a video'})
        
        # Prepare video data
        video_data = {
            'success': True,
            'shortcode': shortcode,
            'owner': post.owner_username,
            'caption': post.caption if post.caption else '',
            'date': post.date_local.isoformat() if post.date_local else '',
            'likes': post.likes,
            'views': post.video_view_count if post.video_view_count else 0,
            'duration': post.video_duration,
            'video_url': post.video_url,
            'thumbnail_url': post.url,  # This is the thumbnail
            'quality': 'HD' if '1080' in post.video_url else 'Standard',
            'title': f"Video by @{post.owner_username}"
        }
        
        return jsonify(video_data)
        
    except instaloader.exceptions.InstaloaderException as e:
        return jsonify({'success': False, 'error': f'Instaloader error: {str(e)}'})
    except Exception as e:
        return jsonify({'success': False, 'error': f'Error: {str(e)}'})

def extract_shortcode(url):
    """Extract shortcode from Instagram URL"""
    patterns = [
        r'instagram\.com/p/([^/?]+)',
        r'instagram\.com/reel/([^/?]+)',
        r'instagram\.com/tv/([^/?]+)',
        r'instagram\.com/p/([^/]+)',
        r'instagram\.com/reel/([^/]+)',
        r'instagram\.com/tv/([^/]+)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

@app.route('/download/<path:filename>')
def download_file(filename):
    return send_from_directory('downloads', filename, as_attachment=True)

if __name__ == '__main__':
    # Install required packages
    try:
        import instaloader
    except ImportError:
        import subprocess
        import sys
        subprocess.check_call([sys.executable, "-m", "pip", "install", "instaloader"])
        print("Instaloader installed successfully!")
    
    # Get port from environment variable for Render
    port = int(os.environ.get('PORT', 5000))
    
    print("\n" + "="*50)
    print("🚀 InstaVid Pro Server Starting...")
    print("="*50)
    print("\n✅ Server is running!")
    print(f"📍 Local URL: http://localhost:{port}")
    print("📱 Mobile responsive: Yes")
    print("✨ Animations: Complex 3D + Glassmorphism")
    print("🎬 Features: Video thumbnails, in-page playback, all metadata")
    print("👨‍⚕️ Credit: Dr. Hamza")
    print("📞 Contact: t.me/Hamza3895")
    print("\n" + "="*50)
    
    app.run(host='0.0.0.0', port=port, debug=False)