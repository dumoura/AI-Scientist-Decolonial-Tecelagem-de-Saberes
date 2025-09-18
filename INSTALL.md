# Guia de Instalação - AI Scientist Decolonial 🚀

## Instalação Rápida

### Pré-requisitos
- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Git

### 1. Clonar o Repositório
```bash
git clone https://github.com/dumoura/ai-scientist-decolonial.git
cd ai-scientist-decolonial
```

### 2. Criar Ambiente Virtual (Recomendado)
```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
# No Linux/Mac:
source venv/bin/activate
# No Windows:
# venv\Scripts\activate
```

### 3. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 4. Configurar APIs (Opcional)
```bash
# Copiar arquivo de exemplo
cp env_example.txt .env

# Editar .env com suas chaves de API
# nano .env  # ou seu editor preferido
```

### 5. Executar Demonstração
```bash
python demo.py
```

## Instalação Completa para Desenvolvimento

### 1. Instalar em Modo Desenvolvimento
```bash
pip install -e .
```

### 2. Instalar Dependências de Desenvolvimento
```bash
pip install pytest black flake8 jupyter
```

### 3. Configurar Jupyter (Para Notebooks)
```bash
jupyter notebook
```

## Configuração de APIs

### APIs Suportadas
- **OpenAI** (GPT-4, GPT-3.5)
- **Anthropic** (Claude)
- **Google** (Gemini)
- **DeepSeek** (Modelos DeepSeek)
- **OpenRouter** (Llama e outros)

### Obter Chaves de API

1. **OpenAI**: https://platform.openai.com/api-keys
2. **Anthropic**: https://console.anthropic.com/
3. **Google**: https://makersuite.google.com/app/apikey
4. **DeepSeek**: https://platform.deepseek.com/
5. **OpenRouter**: https://openrouter.ai/keys

### Configurar Variáveis de Ambiente
```bash
export OPENAI_API_KEY="sua_chave_aqui"
export ANTHROPIC_API_KEY="sua_chave_aqui"
export GEMINI_API_KEY="sua_chave_aqui"
# ... outras chaves
```

## Uso Básico

### 1. Executar Sistema Completo
```bash
python main.py --model gpt-4o-mini --max-generations 3
```

### 2. Apenas Configurar Estrutura
```bash
python main.py --setup-only
```

### 3. Pular Verificação de Novidade
```bash
python main.py --skip-novelty
```

### 4. Usar Ideias Existentes
```bash
python main.py --skip-generation
```

## Verificação da Instalação

### Teste Rápido
```bash
# Verificar importações
python -c "import torch; import anthropic; import openai; print('✅ Dependências OK')"

# Executar demonstração
python demo.py

# Verificar estrutura
python main.py --setup-only
```

### Teste com APIs (Opcional)
```bash
# Configurar uma chave de API primeiro
export OPENAI_API_KEY="sua_chave"

# Executar teste completo
python main.py --model gpt-4o-mini --max-generations 1
```

## Solução de Problemas

### Erro: "No module named..."
```bash
# Reinstalar dependências
pip install -r requirements.txt --force-reinstall
```

### Erro de API Key
```bash
# Verificar se variável está definida
echo $OPENAI_API_KEY

# Redefinir se necessário
export OPENAI_API_KEY="sua_chave_correta"
```

### Erro de Permissão
```bash
# No Linux/Mac, pode precisar de:
chmod +x main.py
```

### Problema com PyTorch
```bash
# Instalar versão específica
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

## Estrutura de Diretórios Após Instalação

```
ai-scientist-decolonial/
├── README.md                    # Documentação principal
├── INSTALL.md                   # Este arquivo
├── CONTRIBUTING.md              # Guia de contribuição
├── LICENSE                      # Licença CC BY-SA 4.0
├── requirements.txt             # Dependências Python
├── setup.py                     # Script de instalação
├── main.py                      # Script principal
├── demo.py                      # Demonstração
├── config.py                    # Configurações
├── ai_scientist_decolonial.py   # Módulo principal
├── idea_generation.py           # Geração de ideias
├── novelty_checker.py           # Verificação de novidade
├── experiment_nanogpt.py        # Experimento nanoGPT
├── AI_Scientist_DecoIdeas_001.ipynb  # Notebook original
├── templates/                   # Templates de experimentos
│   └── nanoGPT_TecelagemDeSaberes/
└── results/                     # Resultados gerados
```

## Próximos Passos

1. **Explorar**: Execute `python demo.py` para ver exemplos
2. **Experimentar**: Use `python main.py` com diferentes modelos
3. **Contribuir**: Leia `CONTRIBUTING.md` para participar
4. **Aprender**: Abra o notebook Jupyter para explorar o código

## Suporte

- **Issues**: https://github.com/dumoura/ai-scientist-decolonial/issues
- **Email**: dumoura@universidade.edu
- **Documentação**: README.md

---

*Bem-vindx à Tecelagem de Saberes! 🌍✨*
