# AI Scientist Decolonial: Tecelagem de Saberes 🌍🤖

*Um sistema de descoberta científica automatizada com perspectiva decolonial*

## 🌱 Sobre o Projeto

Este projeto é uma remixagem crítica e decolonial do trabalho pioneiro "The AI Scientist" da Sakana AI. Enquanto o projeto original focava na automação da descoberta científica, nossa abordagem questiona: **como podemos usar IA para fortalecer saberes ancestrais e práticas comunitárias, em vez de reproduzir violências epistêmicas coloniais?**

### 🎯 Nossa Visão Decolonial

Como professores e pesquisadores comprometidos com a justiça epistêmica, acreditamos que a IA deve:
- **Respeitar** os saberes ancestrais e tradições orais
- **Incluir** comunidades marginalizadas no processo de desenvolvimento
- **Questionar** hegemonias epistêmicas do Norte Global
- **Fortalecer** línguas e culturas em risco
- **Praticar** reciprocidade e relacionalidade

## 🌊 Inspiração: Da Sakana AI à Tecelagem de Saberes

A Sakana AI desenvolveu métodos inspirados na natureza para automatizar completamente o processo de pesquisa científica. Seu sistema:
- Gera ideias de pesquisa automaticamente
- Escreve código e executa experimentos
- Produz manuscritos científicos completos
- Implementa revisão por pares automatizada

**Nossa contribuição decolonial**: Adaptamos essa tecnologia para:
- Gerar ideias que fortalecem comunidades do Sul Global
- Respeitar protocolos culturais e saberes ancestrais
- Validar resultados com anciãos e mestres do saber
- Priorizar impacto social sobre métricas técnicas

## 🧠 Arquitetura do Sistema

### Componentes Principais

1. **`ai_scientist_decolonial.py`** - Núcleo do sistema com integração de múltiplos modelos de IA
2. **`idea_generation.py`** - Geração de ideias com perspectiva decolonial
3. **`novelty_checker.py`** - Verificação de novidade incluindo literatura do Sul Global
4. **`experiment_nanogpt.py`** - Modelo de linguagem para línguas de tradição oral
5. **`config.py`** - Configurações e ideias sementes decoloniais

### 🌀 Inovações Técnicas Decoloniais

#### 1. Embedding Cronotópico Espiral
```python
class CronotopicPositionalEmbedding(nn.Module):
    """
    Representa o tempo como espiral em vez de sequência linear,
    modelando ciclos temporais indígenas (diários, lunares, sazonais, rituais)
    """
```

#### 2. Normalização Cultural
```python
class CulturalNormalization(nn.Module):
    """
    Ancora representações em contextos culturais específicos:
    sagrado, cotidiano, ritual, ancestral
    """
```

#### 3. Atenção Relacional
```python
class RelationalAttention(nn.Module):
    """
    Incorpora relações cosmológicas e conhecimento comunitário
    nas conexões entre tokens
    """
```

## 🚀 Como Usar

### Instalação

```bash
git clone https://github.com/dumoura/ai-scientist-decolonial.git
cd ai-scientist-decolonial
pip install -r requirements.txt
```

### Configuração de APIs

Configure suas chaves de API:
```bash
export OPENAI_API_KEY="sua_chave_openai"
export ANTHROPIC_API_KEY="sua_chave_anthropic"
export GEMINI_API_KEY="sua_chave_gemini"
# ... outras chaves conforme necessário
```

### Execução Básica

```python
from ai_scientist_decolonial import create_client
from idea_generation import generate_ideas
from novelty_checker import check_idea_novelty
from config import get_experiment_config

# Configurar experimento
config = get_experiment_config()
client, model = create_client(config["model_name"])

# Gerar ideias decoloniais
ideas = generate_ideas(
    base_dir="templates/nanoGPT_TecelagemDeSaberes",
    client=client,
    model=model,
    max_num_generations=5
)

# Verificar novidade
ideas = check_idea_novelty(ideas, base_dir, client, model)
```

## 🎓 Contexto Pedagógico

Este projeto foi desenvolvido como material didático para o curso **"IA e Decolonialidade"**, onde exploramos:

### 🤔 Questões Críticas
- Como a IA pode reproduzir ou questionar colonialidades?
- Que responsabilidades temos ao desenvolver tecnologias "inteligentes"?
- Como incluir comunidades marginalizadas no desenvolvimento de IA?
- Qual o papel da universidade na democratização do conhecimento?

### 📚 Referências Teóricas
- **Bakhtin**: Dialogismo e polifonia nos modelos de linguagem
- **Freire**: Pedagogia crítica aplicada à IA
- **Kilomba**: Descolonização do conhecimento
- **Santos**: Epistemologias do Sul

### 🌍 Princípios Decoloniais
1. **Respeito** aos saberes ancestrais
2. **Reciprocidade** com as comunidades
3. **Relacionalidade** em vez de individualismo
4. **Responsabilidade** epistêmica e social

## 💡 Ideias Sementes Decoloniais

### 1. Ancoragem Cultural das Representações
Normalização que ancora representações em contextos culturais específicos, mantendo riqueza dialetal e respeitando protocolos linguísticos.

### 2. Transformer com Tempo Espiral
Substitui encoding posicional linear por embedding cronotópico que modela ciclos temporais indígenas.

### 3. Ecolocalização Narrativa Temática
Sistema de mapeamento que correlaciona narrativas a temas culturais locais, validado por anciãos.

## 🔬 Experimentos e Validação

### Métricas Decoloniais
Em vez de apenas métricas técnicas, avaliamos:
- **Coerência cultural** validada por falantes nativos
- **Respeito aos protocolos** linguísticos e culturais
- **Fortalecimento comunitário** e preservação de saberes
- **Impacto social** e sustentabilidade

### Metodologia Participativa
- Rodas de escuta com a comunidade
- Validação por anciãos e mestres do saber
- Oficinas colaborativas de desenvolvimento
- Feedback contínuo e iterativo

## 🤝 Contribuições

Convidamos contribuições que:
- Respeitem os princípios decoloniais
- Incluam perspectivas do Sul Global
- Fortaleçam comunidades marginalizadas
- Questionem hegemonias epistêmicas

### Como Contribuir
1. Fork o repositório
2. Crie uma branch para sua contribuição
3. Desenvolva seguindo os princípios decoloniais
4. Submeta um pull request com contexto cultural

## 📖 Estrutura do Repositório

```
ai-scientist-decolonial/
├── README.md                          # Este arquivo
├── requirements.txt                   # Dependências Python
├── config.py                         # Configurações e ideias sementes
├── ai_scientist_decolonial.py        # Sistema principal
├── idea_generation.py                # Geração de ideias decoloniais
├── novelty_checker.py                # Verificação de novidade
├── experiment_nanogpt.py             # Modelo de linguagem decolonial
├── AI_Scientist_DecoIdeas_001.ipynb  # Notebook original de experimentação
└── templates/                        # Templates de experimentos
    └── nanoGPT_TecelagemDeSaberes/   # Experimento principal
        ├── prompt.json               # Prompts do sistema
        ├── seed_ideas.json          # Ideias sementes
        └── experiment.py            # Código do experimento
```

## 🎯 Próximos Passos

- [ ] Implementar interface web para comunidades
- [ ] Integrar com APIs de línguas indígenas
- [ ] Desenvolver métricas de impacto cultural
- [ ] Criar materiais pedagógicos multilíngues
- [ ] Estabelecer parcerias com comunidades tradicionais

## 🌟 Reconhecimentos

- **Sakana AI** pelo trabalho original inspirador
- **Comunidades indígenas** e tradicionais pelos saberes ancestrais
- **Estudantes** pelas discussões críticas e criativas
- **Movimento decolonial** pelas bases teóricas

## 📜 Licença

Este projeto é licenciado sob Creative Commons BY-SA 4.0, garantindo:
- Uso livre para fins educacionais e comunitários
- Atribuição aos autores originais
- Compartilhamento sob a mesma licença
- Respeito aos direitos das comunidades tradicionais

## 📧 Contato

Para dúvidas, sugestões ou colaborações:
- **Professor**: dumoura@universidade.edu
- **Curso**: IA e Decolonialidade
- **Laboratório**: Tecelagem de Saberes

---

*"A tecnologia deve servir à vida, não o contrário. Que nossa IA seja ponte, não muro; que seja abraço, não punho fechado."*

**#IADecolonial #TecelagemDeSaberes #EpistemologiasDoSul #TecnologiaComunitária**
# AI-Scientist-Decolonial-Tecelagem-de-Saberes
