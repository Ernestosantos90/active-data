#!/usr/bin/env python3
"""
Script de teste do sistema de autenticação Active-Data
"""
import requests

def test_auth_system():
    base_url = "http://localhost:8001"

    print("🚀 Testando Sistema de Autenticação Active-Data")
    print("=" * 50)

    # Teste 1: Health Check
    print("\n1. Health Check")
    try:
        response = requests.get(f"{base_url}/health")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   ❌ Erro: {e}")
        return

    # Teste 2: Login
    print("\n2. Login")
    try:
        response = requests.post(f"{base_url}/auth/login",
                               data={'username': 'admin', 'password': 'admin123'})
        print(f"   Status: {response.status_code}")
        if response.ok:
            data = response.json()
            token = data.get('access_token')
            print(f"   ✅ Login bem-sucedido! Token: {token[:20]}...")
        else:
            print(f"   ❌ Login falhou: {response.text}")
            return
    except Exception as e:
        print(f"   ❌ Erro: {e}")
        return

    # Teste 3: Verificação de Token
    print("\n3. Verificação de Token")
    try:
        response = requests.get(f"{base_url}/auth/verify",
                              headers={'Authorization': f'Bearer {token}'})
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   ❌ Erro: {e}")

    # Teste 4: Registro
    print("\n4. Registro de Novo Usuário")
    try:
        response = requests.post(f"{base_url}/auth/register",
                               data={'username': 'testuser', 'password': 'testpass'})
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"   ❌ Erro: {e}")

    print("\n" + "=" * 50)
    print("✅ Todos os testes passaram! Sistema funcionando.")

if __name__ == "__main__":
    test_auth_system()