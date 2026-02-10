# JV Web Solutions - Site Futurista

Site profissional de desenvolvimento web com design futurista e moderno.

## 🚀 Tecnologias Utilizadas

- **HTML5** - Estrutura semântica
- **CSS3** - Animações e efeitos futuristas
- **JavaScript** - Interatividade e animações
- **Python/Flask** - Backend API REST

## ✨ Características

- Design futurista com efeitos de glitch e neon
- Animações suaves e interativas
- Formulário de contato funcional
- Backend Python para gerenciar mensagens
- Totalmente responsivo
- Efeitos de partículas no mouse
- Animação de digitação
- Janela de código animada

## 📦 Instalação

### 1. Clone ou baixe o projeto

### 2. Instale as dependências Python

```bash
pip install -r requirements.txt
```

### 3. Execute o servidor backend

```bash
python server.py
```

O servidor estará rodando em `http://localhost:5000`

### 4. Abra o site

Abra o arquivo `index.html` no seu navegador ou use um servidor local:

```bash
# Usando Python
python -m http.server 8000

# Ou usando Node.js
npx http-server
```

Acesse `http://localhost:8000`

## 🎨 Estrutura do Projeto

```
jv-web-solutions/
│
├── index.html          # Página principal
├── style.css           # Estilos e animações
├── script.js           # JavaScript interativo
├── server.py           # Backend Flask API
├── requirements.txt    # Dependências Python
├── README.md          # Documentação
│
└── data/              # Dados salvos (criado automaticamente)
    └── contacts.json  # Mensagens de contato
```

## 🔌 API Endpoints

### GET /
Informações da API

### POST /api/contact
Enviar mensagem de contato
```json
{
  "name": "Nome",
  "email": "email@exemplo.com",
  "message": "Mensagem"
}
```

### GET /api/contacts
Listar todas as mensagens

### GET /api/stats
Estatísticas do site

### GET /api/health
Verificar saúde da API

## 🎯 Funcionalidades

### Frontend
- ✅ Navbar com efeito de scroll
- ✅ Hero section com animação de glitch
- ✅ Texto digitado animado
- ✅ Janela de código com syntax highlighting
- ✅ Cards de serviços com hover effects
- ✅ Portfólio de projetos
- ✅ Formulário de contato funcional
- ✅ Efeitos de partículas no mouse
- ✅ Animações de entrada para elementos
- ✅ Design totalmente responsivo

### Backend
- ✅ API REST com Flask
- ✅ Salvamento de mensagens em JSON
- ✅ Validação de dados
- ✅ CORS habilitado
- ✅ Estatísticas de contatos
- ✅ Health check endpoint

## 🎨 Personalização

### Cores
Edite as variáveis CSS em `style.css`:
```css
:root {
    --primary-color: #00ff88;
    --secondary-color: #0088ff;
    --accent-color: #ff0088;
    --bg-dark: #0a0a0f;
    --bg-darker: #050508;
}
```

### Conteúdo
- Edite `index.html` para alterar textos e estrutura
- Modifique `script.js` para ajustar animações
- Atualize `server.py` para adicionar novos endpoints

## 📱 Responsividade

O site é totalmente responsivo e se adapta a:
- 📱 Smartphones
- 📱 Tablets
- 💻 Desktops
- 🖥️ Telas grandes

## 🚀 Deploy

### Frontend
Pode ser hospedado em:
- GitHub Pages
- Netlify
- Vercel
- Qualquer servidor web

### Backend
Pode ser hospedado em:
- Heroku
- PythonAnywhere
- AWS
- DigitalOcean

## 📄 Licença

Este projeto é de código aberto e está disponível para uso pessoal e comercial.

## 👨‍💻 Desenvolvido por

**JV Web Solutions**
- 📧 Email: contato@jvwebsolutions.com
- 📱 Telefone: +55 (11) 99999-9999
- 📍 Localização: São Paulo, Brasil

---

**&lt;/&gt; Desenvolvido com tecnologia de ponta**
