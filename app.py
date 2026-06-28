from flask import Flask, render_template, request
import requests
import json

app = Flask(__name__)

def check_url_safety(url):
    """
    Check URL for safety (simulated for demo)
    """
    # Convert to lowercase for checking
    url_lower = url.lower()
    
        # List of suspicious patterns
    suspicious_patterns = [
        ('login', 'Contains "login" - often fake login pages'),
        ('verify', 'Contains "verify" - verification scams'),
        ('bank', 'Contains "bank" - financial institution impersonation'),
        ('account', 'Contains "account" - account takeover attempts'),
        ('secure', 'Contains "secure" - fake security claims'),
        ('update', 'Contains "update" - fake update/urgent action required'),
        ('password', 'Contains "password" - password reset/credential theft'),
        
        # Urgency/Scarcity tactics
        ('urgent', 'Contains "urgent" - creates false urgency'),
        ('immediate', 'Contains "immediate" - pressure tactic'),
        ('limited', 'Contains "limited" - fake scarcity'),
        ('act now', 'Contains "act now" - pressure to act quickly'),
        
        # Social engineering
        ('confirm', 'Contains "confirm" - confirmation scams'),
        ('validate', 'Contains "validate" - validation scams'),
        ('authenticate', 'Contains "authenticate" - authentication scams'),
        
        # Financial incentives
        ('free', 'Contains "free" - too-good-to-be-true offers'),
        ('reward', 'Contains "reward" - fake rewards/giveaways'),
        ('bonus', 'Contains "bonus" - fake bonuses/incentives'),
        ('win', 'Contains "win" - fake lottery/prize scams'),
        
        # Tech support scams
        ('support', 'Contains "support" - fake tech support'),
        ('help', 'Contains "help" - fake assistance offers'),
        ('customer', 'Contains "customer" - fake customer service'),
        
        # Brand impersonation
        ('paypal', 'Contains "paypal" - payment service impersonation'),
        ('whatsapp', 'Contains "whatsapp" - messaging app scams'),
        ('facebook', 'Contains "facebook" - social media scams'),
        ('netflix', 'Contains "netflix" - streaming service scams'),
        
        # File/malware related
        ('download', 'Contains "download" - malicious file downloads'),
        ('install', 'Contains "install" - fake software installation'),
        ('update', 'Contains "update" - fake software updates'),
        ('patch', 'Contains "patch" - fake security patches'),
    ]

    # Enhanced dangerous domains - more realistic sounding
    dangerous_domains = [
        # Phishing domains
        'secure-login-bank.com',
        'verify-account-now.com',
        'password-reset-secure.com',
        'update-your-info.com',
        
        # Financial scams
        'free-bitcoin-generator.com',
        'crypto-investment-opportunity.com',
        'stock-trading-signals.net',
        'forex-profit-guaranteed.com',
        
        # Shopping/auction scams
        'amazon-discount-vouchers.com',
        'iphone-free-giveaway.com',
        'win-macbook-pro.com',
        'aliexpress-coupons-2024.com',
        
        # Streaming service scams
        'netflix-premium-free.com',
        'spotify-premium-account.com',
        'youtube-premium-hack.com',
        'disney-plus-free-access.com',
        
        # Social media scams
        'facebook-security-check.com',
        'instagram-verification-badge.com',
        'tiktok-followers-boost.com',
        'twitter-blue-verification.net',
        
        # Malaysian specific scams (for local context)
        'maybank-secure-login.net',
        'cimb-clicks-verify.com',
        'poslaju-track-package.com',
        'lhdn-tax-refund-claim.com',
        'touchngo-reload-bonus.com',
        'grab-rewards-claim.com',
        
        # Tech support scams
        'microsoft-support-center.com',
        'windows-security-update.net',
        'apple-support-verify.com',
        'google-account-recovery.com',
        
        # Employment scams
        'work-from-home-earnings.com',
        'part-time-job-malaysia.net',
        'quick-money-online.com',
        'data-entry-jobs-remote.com',
        
        # Education scams
        'uitm-student-portal-login.com',
        'exam-papers-download.com',
        'assignment-help-cheap.com',
        'certificate-verification.org',
        
        # Lottery/gambling scams
        'magnum-4d-results-today.com',
        'sports-toto-winner.com',
        'damacai-lucky-draw.com',
        'casino-online-bonus.com',
    ]
    
    # Check for dangerous domains
    for domain in dangerous_domains:
        if domain in url_lower:
            return {
                'safe': False,
                'risk_level': 'HIGH',
                'reason': f'Known dangerous domain: {domain}',
                'advice': 'DO NOT VISIT THIS SITE! This is a known malicious website.'
            }
    
    # Check for suspicious patterns
    for pattern, reason in suspicious_patterns:
        if pattern in url_lower:
            return {
                'safe': False,
                'risk_level': 'MEDIUM',
                'reason': reason,
                'advice': 'Be very careful! This could be a phishing attempt.'
            }
    
    # Check for HTTPS
    if url_lower.startswith('http://'):
        return {
            'safe': True,
            'risk_level': 'LOW',
            'warning': 'Website uses HTTP (not secure)',
            'advice': 'This site does not use HTTPS. Avoid entering sensitive information.'
        }
    
    # Check if URL is too short (suspicious)
    if len(url) < 10:
        return {
            'safe': False,
            'risk_level': 'HIGH',
            'reason': 'URL is unusually short',
            'advice': 'Very short URLs are often used for masking malicious links.'
        }
    
    # If all checks pass
    return {
        'safe': True,
        'risk_level': 'VERY LOW',
        'reason': 'URL appears safe',
        'advice': 'Always double-check URLs before clicking, even if they appear safe.'
    }

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    scanned_url = ""
    
    if request.method == 'POST':
        # Get URL from form
        scanned_url = request.form.get('url', '').strip()
        
        if scanned_url:
            # Add http:// if missing
            if not scanned_url.startswith(('http://', 'https://')):
                scanned_url = 'https://' + scanned_url
            
            # Check URL safety
            result = check_url_safety(scanned_url)
    
    return render_template('index.html', result=result, url=scanned_url)

if __name__ == '__main__':
    print("=" * 60)
    print("URL SAFETY CHECKER - CSC662 Project")
    print("Server starting on: http://localhost:5050")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    app.run(debug=True, port=5050, host='0.0.0.0')