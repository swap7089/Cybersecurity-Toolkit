from django.shortcuts import render
from django.http import JsonResponse
import hashlib
import base64

def toolkit_page(request):
    return render(request, 'toolkit/toolkit.html')

#1. Password Strength Checker
def password_strength_checker(request):
    password = request.GET.get('password', '')
    if not password:
        return JsonResponse({'error': 'No password provided'})
    
    strength = 'Weak'
    if len(password) > 8 and any(char.isdigit() for char in password) and any(char.isalpha() for char in password):
        strength = 'Medium'
    if len(password) > 12 and any(not char.isalnum() for char in password):
        strength = 'Strong'
    
    return JsonResponse({'password': password, 'strength': strength})

#2. Hash Generator
def hash_generator(request):
    text = request.GET.get('text', '')
    algorithm = request.GET.get('algorithm', 'md5')
    if not text:
        return JsonResponse({'error': 'No text provided'})
    
    hash_obj = getattr(hashlib, algorithm, hashlib.md5)()
    hash_obj.update(text.encode())
    return JsonResponse({'text': text, 'hash': hash_obj.hexdigest(), 'algorithm': algorithm})

#3. Base64 Encoder/Decoder
def base64_tool(request):
    text = request.GET.get('text', '')
    action = request.GET.get('action', 'encode')
    if not text:
        return JsonResponse({'error': 'No text provided'})
    
    if action == 'encode':
        result = base64.b64encode(text.encode()).decode()
    elif action == 'decode':
        try:
            result = base64.b64decode(text).decode()
        except Exception as e:
            return JsonResponse({'error': 'Decoding failed', 'details': str(e)})
    else:
        return JsonResponse({'error': 'Invalid action'})
    
    return JsonResponse({'text': text, 'result': result, 'action': action})

#4. Caesar Cipher Encoder/Decoder
def caesar_cipher(request):
    text = request.GET.get('text', '')
    shift = int(request.GET.get('shift', 0))
    if not text:
        return JsonResponse({'error': 'No text provided'})
    
    action = request.GET.get('action', 'encode')
    result = ''
    
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            if action == 'encode':
                result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
            elif action == 'decode':
                result += chr((ord(char) - shift_base - shift) % 26 + shift_base)
        else:
            result += char
    
    return JsonResponse({'text': text, 'result': result, 'shift': shift, 'action': action})

import ipaddress

#5. IP Address Validator
def ip_address_validator(request):
    ip = request.GET.get('ip', '')
    try:
        ip_obj = ipaddress.ip_address(ip)
        return JsonResponse({'ip': ip, 'valid': True, 'version': ip_obj.version})
    except ValueError:
        return JsonResponse({'ip': ip, 'valid': False})

import re

#6. Email Validator
def email_validator(request):
    email = request.GET.get('email', '')
    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    valid = bool(re.match(regex, email))
    return JsonResponse({'email': email, 'valid': valid})

#7. Password Generator
def port_scanner(request):
    target = request.GET.get('target', 'localhost')
    common_ports = {
        21: 'FTP',
        22: 'SSH',
        80: 'HTTP',
        443: 'HTTPS'
    }
    results = {port: 'open' if port % 2 == 0 else 'closed' for port in common_ports}  # Mock results
    return JsonResponse({'target': target, 'results': results})

import random
import string
#8. Port Scanner
def password_generator(request):
    length = int(request.GET.get('length', 12))
    include_special = request.GET.get('include_special', 'true').lower() == 'true'
    
    characters = string.ascii_letters + string.digits
    if include_special:
        characters += string.punctuation
    
    password = ''.join(random.choices(characters, k=length))
    return JsonResponse({'length': length, 'password': password})

#9. Reverse String
def text_obfuscator(request):
    text = request.GET.get('text', '')
    obfuscated = ''.join(f'\\u{ord(char):04x}' for char in text)
    return JsonResponse({'original': text, 'obfuscated': obfuscated})

#10. Text Obfuscator
def xor_cipher(request):
    text = request.GET.get('text', '')
    key = request.GET.get('key', '')
    if not text or not key:
        return JsonResponse({'error': 'Text and key are required'})
    
    encrypted = ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(text))
    return JsonResponse({'original': text, 'key': key, 'encrypted': encrypted})

#11. Reverse String
def reverse_string(request):
    text = request.GET.get('text', '')
    reversed_text = text[::-1]
    return JsonResponse({'original': text, 'reversed': reversed_text})
