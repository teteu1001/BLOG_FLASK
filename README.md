# Blog Flask

Um blog completo desenvolvido com Flask, SQLAlchemy e Bootstrap 5. Este projeto demonstra conceitos intermediários de desenvolvimento web com Python.

## 🚀 Funcionalidades

- ✅ **CRUD Completo** - Criar, ler, atualizar e deletar posts
- ✅ **Busca Full-text** - Busca em título, conteúdo e autor
- ✅ **Paginação** - Navegação eficiente entre posts
- ✅ **Validação de Formulários** - WTForms com validação client e server-side
- ✅ **Design Responsivo** - Bootstrap 5 com CSS customizado
- ✅ **Mensagens Flash** - Feedback visual para usuários
- ✅ **Tratamento de Erros** - Páginas 404 e 500 personalizadas
- ✅ **Preview Markdown** - Visualização em tempo real
- ✅ **Estatísticas** - Contadores e métricas
- ✅ **Interface Intuitiva** - UX moderna e amigável

## 🛠️ Tecnologias

### Backend
- **Flask 2.3.3** - Framework web Python
- **Flask-SQLAlchemy** - ORM para banco de dados
- **Flask-WTF** - Validação de formulários e CSRF
- **SQLite** - Banco de dados leve e portável

### Frontend
- **Bootstrap 5** - Framework CSS responsivo
- **Font Awesome 6** - Ícones vetoriais
- **Jinja2** - Template engine
- **JavaScript Vanilla** - Interações client-side

## 📁 Estrutura do Projeto

```
blog_flask/
├── app.py                 # Aplicação principal Flask
├── requirements.txt       # Dependências Python
├── README.md             # Documentação
├── templates/            # Templates Jinja2
│   ├── base.html        # Template base com layout
│   ├── index.html       # Página inicial com lista de posts
│   ├── post.html        # Página de post individual
│   ├── create_post.html # Formulário de criação/edição
│   ├── about.html       # Página sobre o projeto
│   ├── 404.html        # Página de erro 404
│   └── 500.html        # Página de erro 500
└── static/              # Arquivos estáticos
    ├── css/
    │   └── style.css   # Estilos customizados
    └── js/
        └── script.js   # JavaScript principal
```

## 🚀 Instalação e Execução

### 1. Clonar o repositório
```bash
git clone <repositório>
cd blog_flask
```

### 2. Criar ambiente virtual
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependências
```bash
pip install -r requirements.txt
```

### 4. Executar a aplicação
```bash
python app.py
```

A aplicação estará disponível em `http://localhost:5000`

## 📋 Rotas da Aplicação

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Lista todos os posts (com paginação e busca) |
| GET/POST | `/post/new` | Formulário para criar novo post |
| GET | `/post/<id>` | Visualiza post específico |
| GET/POST | `/post/<id>/edit` | Edita post existente |
| POST | `/post/<id>/delete` | Deleta post |
| GET | `/about` | Página sobre o projeto |

## 🎯 Conceitos Demonstrados

### Flask Intermediário
- **Blueprints** (pode ser implementado)
- **Context Processors**
- **Error Handlers**
- **Before Request Hooks**
- **Session Management**

### SQLAlchemy ORM
- **Modelos de dados**
- **Relacionamentos** (pode ser expandido)
- **Query Builder**
- **Paginação**
- **Migrations** (pode ser adicionado)

### WTForms
- **Validação de campos**
- **CSRF Protection**
- **Custom Validators**
- **File Upload** (pode ser adicionado)

### Frontend Avançado
- **Componentes Reutilizáveis**
- **JavaScript Modular**
- **CSS Custom Properties**
- **Responsive Design**
- **Accessibility**

## 🔧 Configuração

### Variáveis de Ambiente
```python
app.config['SECRET_KEY'] = 'sua-chave-secreta-aqui'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
```

### Banco de Dados
O projeto usa SQLite por padrão, mas pode ser facilmente configurado para PostgreSQL ou MySQL:

```python
# PostgreSQL
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:pass@localhost/blog'

# MySQL
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://user:pass@localhost/blog'
```

## 🎨 Customização

### Adicionar Novos Campos
1. Atualize o modelo `Post` em `app.py`
2. Modifique o formulário `PostForm`
3. Atualize os templates correspondentes
4. Execute migrações do banco de dados

### Mudar o Tema
1. Modifique `static/css/style.css`
2. Altere variáveis CSS no início do arquivo
3. Adicione novas classes Bootstrap

### Adicionar Funcionalidades
- **Sistema de Usuários**: Flask-Login
- **Comentários**: Novo modelo `Comment`
- **Tags**: Sistema de categorização
- **Upload de Imagens**: Flask-Uploads
- **API REST**: Flask-RESTful

## 🧪 Testes

```bash
# Instalar dependências de teste
pip install pytest pytest-flask

# Executar testes
pytest tests/
```

## 📱 Deploy

### Heroku
```bash
# Instalar Heroku CLI
heroku create
git push heroku main
```

### Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```

## 🔒 Segurança

- ✅ CSRF Protection com Flask-WTF
- ✅ Validação de entrada de dados
- ✅ SQL Injection protection via SQLAlchemy
- ⚠️ Adicionar autenticação em produção
- ⚠️ Configurar HTTPS em produção

## 📈 Performance

- ✅ Paginação para grandes volumes de dados
- ✅ CSS e JavaScript minificados
- ⚠️ Implementar cache (Redis/Memcached)
- ⚠️ Otimizar queries N+1
- ⚠️ CDN para assets estáticos

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está licenciado sob a MIT License.

## 🆘 Suporte

- 📧 Email: suporte@exemplo.com
- 💬 Discord: [Link do servidor]
- 🐛 Issues: [GitHub Issues]

## 🙏 Agradecimentos

- Flask Team pelo framework incrível
- Bootstrap pela UI components
- Font Awesome pelos ícones
- Comunidade Python pelo suporte

---

**Desenvolvido com ❤️ usando Flask**
