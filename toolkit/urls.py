from django.urls import path
from . import views

urlpatterns = [
    path('', views.toolkit_page, name='toolkit_page'),
    path('password-strength/', views.password_strength_checker, name='password_strength_checker'),
    path('hash-generator/', views.hash_generator, name='hash_generator'),
    path('base64-tool/', views.base64_tool, name='base64_tool'),
    path('caesar-cipher/', views.caesar_cipher, name='caesar_cipher'),
    path('ip-validator/', views.ip_address_validator, name='ip_address_validator'),
    path('email-validator/', views.email_validator, name='email_validator'),
    path('port-scanner/', views.port_scanner, name='port_scanner'),
    path('reverse-string/', views.reverse_string, name='reverse_string'),
    path('password-generator/', views.password_generator, name='password_generator'),
    path('text-obfuscator/', views.text_obfuscator, name='text_obfuscator'),
    path('xor-cipher/', views.xor_cipher, name='xor_cipher'),
]
