#!/usr/bin/env python3
"""
JV Web Solutions - Backend Server
Flask API para gerenciar contatos e funcionalidades do site
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__)
CORS(app)  # Permite requisições do frontend

# Configurações
DATA_DIR = 'data'
CONTACTS_FILE = os.path.join(DATA_DIR, 'contacts.json')

# Criar diretório de dados se não existir
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Inicializar arquivo de contatos se não existir
if not os.path.exists(CONTACTS_FILE):
    with open(CONTACTS_FILE, 'w', encoding='utf-8') as f:
        json.dump([], f)


def load_contacts():
    """Carrega contatos do arquivo JSON"""
    try:
        with open(CONTACTS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Erro ao carregar contatos: {e}")
        return []


def save_contacts(contacts):
    """Salva contatos no arquivo JSON"""
    try:
        with open(CONTACTS_FILE, 'w', encoding='utf-8') as f:
            json.dump(contacts, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Erro ao salvar contatos: {e}")
        return False


@app.route('/')
def home():
    """Rota principal da API"""
    return jsonify({
        'message': 'JV Web Solutions API',
        'version': '1.0.0',
        'status': 'online',
        'endpoints': {
            'POST /api/contact': 'Enviar mensagem de contato',
            'GET /api/contacts': 'Listar todas as mensagens',
            'GET /api/stats': 'Estatísticas do site'
        }
    })


@app.route('/api/contact', methods=['POST'])
def create_contact():
    """Recebe e salva mensagem de contato"""
    try:
        data = request.get_json()
        
        # Validação básica
        required_fields = ['name', 'email', 'message']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({
                    'error': f'Campo obrigatório ausente: {field}'
                }), 400
        
        # Criar registro de contato
        contact = {
            'id': datetime.now().timestamp(),
            'name': data['name'],
            'email': data['email'],
            'message': data['message'],
            'timestamp': data.get('timestamp', datetime.now().isoformat()),
            'status': 'new'
        }
        
        # Carregar contatos existentes
        contacts = load_contacts()
        contacts.append(contact)
        
        # Salvar contatos
        if save_contacts(contacts):
            return jsonify({
                'success': True,
                'message': 'Mensagem recebida com sucesso!',
                'contact_id': contact['id']
            }), 201
        else:
            return jsonify({
                'error': 'Erro ao salvar mensagem'
            }), 500
            
    except Exception as e:
        return jsonify({
            'error': f'Erro no servidor: {str(e)}'
        }), 500


@app.route('/api/contacts', methods=['GET'])
def get_contacts():
    """Lista todas as mensagens de contato"""
    try:
        contacts = load_contacts()
        return jsonify({
            'success': True,
            'count': len(contacts),
            'contacts': contacts
        })
    except Exception as e:
        return jsonify({
            'error': f'Erro ao carregar contatos: {str(e)}'
        }), 500


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Retorna estatísticas do site"""
    try:
        contacts = load_contacts()
        
        # Calcular estatísticas
        total_contacts = len(contacts)
        new_contacts = len([c for c in contacts if c.get('status') == 'new'])
        
        # Contatos por dia (últimos 7 dias)
        today = datetime.now().date()
        contacts_by_day = {}
        
        for contact in contacts:
            try:
                contact_date = datetime.fromisoformat(contact['timestamp']).date()
                date_str = contact_date.isoformat()
                contacts_by_day[date_str] = contacts_by_day.get(date_str, 0) + 1
            except:
                pass
        
        return jsonify({
            'success': True,
            'stats': {
                'total_contacts': total_contacts,
                'new_contacts': new_contacts,
                'contacts_by_day': contacts_by_day
            }
        })
    except Exception as e:
        return jsonify({
            'error': f'Erro ao calcular estatísticas: {str(e)}'
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Verifica saúde da API"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat()
    })


if __name__ == '__main__':
    print("""
    ╔═══════════════════════════════════════╗
    ║   JV Web Solutions - Backend Server   ║
    ║                                       ║
    ║   🚀 Servidor iniciado com sucesso!   ║
    ║   📡 API rodando em:                  ║
    ║      http://localhost:5000            ║
    ║                                       ║
    ║   Endpoints disponíveis:              ║
    ║   • GET  /                            ║
    ║   • POST /api/contact                 ║
    ║   • GET  /api/contacts                ║
    ║   • GET  /api/stats                   ║
    ║   • GET  /api/health                  ║
    ╚═══════════════════════════════════════╝
    """)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
