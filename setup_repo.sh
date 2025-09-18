#!/bin/bash

# Script de configuração automática do repositório AI Scientist Decolonial
# Execute este script para configurar o repositório no GitHub

echo "🌍 AI Scientist Decolonial - Setup do Repositório"
echo "================================================="

# Verificar se git está instalado
if ! command -v git &> /dev/null; then
    echo "❌ Git não está instalado. Por favor, instale o Git primeiro."
    exit 1
fi

# Verificar se gh CLI está instalado
if ! command -v gh &> /dev/null; then
    echo "⚠️  GitHub CLI (gh) não está instalado."
    echo "   Você pode instalar em: https://cli.github.com/"
    echo "   Ou criar o repositório manualmente no GitHub."
fi

# Inicializar repositório git se não existir
if [ ! -d ".git" ]; then
    echo "📁 Inicializando repositório Git..."
    git init
    git branch -M main
fi

# Adicionar arquivos ao git
echo "📝 Adicionando arquivos ao repositório..."
git add .

# Fazer commit inicial
echo "💾 Fazendo commit inicial..."
git commit -m "feat: implementação inicial do AI Scientist Decolonial

- Sistema de geração de ideias com perspectiva decolonial
- Arquitetura Transformer modificada para línguas orais
- Validação comunitária e métricas culturais
- Inspirado na Sakana AI, remixado para o Sul Global

Inclui:
- Embedding cronotópico espiral
- Normalização cultural contextual
- Atenção relacional comunitária
- Documentação completa em português"

# Tentar criar repositório no GitHub com gh CLI
if command -v gh &> /dev/null; then
    echo "🚀 Tentando criar repositório no GitHub..."
    
    # Verificar se usuário está logado
    if gh auth status &> /dev/null; then
        # Criar repositório
        gh repo create ai-scientist-decolonial \
            --description "Sistema de descoberta científica automatizada com perspectiva decolonial - Tecelagem de Saberes. Inspirado na Sakana AI, remixado para fortalecer saberes ancestrais e práticas comunitárias do Sul Global." \
            --public \
            --source . \
            --remote origin \
            --push
        
        echo "✅ Repositório criado e arquivos enviados!"
        echo "🔗 Acesse: https://github.com/$(gh api user --jq .login)/ai-scientist-decolonial"
    else
        echo "⚠️  Você não está logado no GitHub CLI."
        echo "   Execute: gh auth login"
        echo "   Depois execute este script novamente."
    fi
else
    echo "📋 Para criar o repositório manualmente:"
    echo "   1. Acesse https://github.com/new"
    echo "   2. Nome: ai-scientist-decolonial"
    echo "   3. Descrição: Sistema de descoberta científica automatizada com perspectiva decolonial"
    echo "   4. Público"
    echo "   5. NÃO inicialize com README (já temos um)"
    echo ""
    echo "   Depois execute:"
    echo "   git remote add origin https://github.com/dumoura/ai-scientist-decolonial.git"
    echo "   git push -u origin main"
fi

echo ""
echo "🎉 Setup concluído!"
echo ""
echo "📚 Próximos passos:"
echo "   • Leia o README.md para entender o projeto"
echo "   • Execute 'python demo.py' para ver uma demonstração"
echo "   • Configure suas chaves de API (veja INSTALL.md)"
echo "   • Execute 'python main.py' para gerar ideias decoloniais"
echo ""
echo "🌟 Lembre-se: Este projeto é sobre fortalecer comunidades"
echo "    e saberes ancestrais através da tecnologia!"

# Tornar o script executável
chmod +x setup_repo.sh
