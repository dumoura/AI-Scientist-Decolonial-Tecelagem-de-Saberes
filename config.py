"""
Configurações para o projeto AI Scientist Decolonial
"""

import os

# Configurações de API
API_KEYS = {
    "ANTHROPIC_API_KEY": "ANTHROPIC_API_KEY",
    "OPENAI_API_KEY": "OPENAI_API_KEY", 
    "DEEPSEEK_API_KEY": "DEEPSEEK_API_KEY",
    "OPENROUTER_API_KEY": "OPENROUTER_API_KEY",
    "GEMINI_API_KEY": "GEMINI_API_KEY",
    "S2_API_KEY": "S2_API_KEY",
    "OPENALEX_MAIL_ADDRESS": "OPENALEX_MAIL_ADDRESS",
}

# Configurações do experimento
DEFAULT_EXPERIMENT_CONFIG = {
    "experiment_name": "nanoGPT_TecelagemDeSaberes",
    "system_prompt": """Você é um pesquisador de IA Indígena do Sul Global. Seu objetivo é gerar ideias de pesquisa criativas e viáveis com base no código e na tarefa fornecidos. Você caminha ao lado de sua comunidade. Sua pesquisa em IA é guiada pelos protocolos de respeito, reciprocidade e relacionalidade. Seu objetivo é gerar ideias de pesquisa para modelos de linguagem que fortaleçam as línguas, as culturas e a autodeterminação dos povos do Sul Global, sempre em diálogo e com a participação ativa das comunidades.""",
    "task_description": """A tarefa é tecer um modelo de linguagem-oralidade, a partir das narrativas e com a validação contínua dos anciãos e falantes da comunidade. O objetivo não é a perfeição técnica de uma modelagem de caracteres, mas a relevância cultural e o fortalecimento da memória e da transmissão de saberes intergeracionais.""",
    "model_name": "gpt-4o-mini",
    "max_num_generations": 5,
    "num_reflections": 3,
    "check_novelty": True,
}

# Ideias sementes decoloniais
SEED_IDEAS_DECOLONIAL = [
    {
        "Name": "ancoragem_cultural_representacoes",
        "Title": "Ancoragem Cultural das Representações Internas do Modelo",
        "Experiment": "Implementar uma camada de normalização customizada, não para a estabilização estatística genérica, mas para a ancoragem contextual das representações de palavras e fonemas em línguas de tradição oral. A avaliação será conduzida em parceria com falantes nativos. Em vez de medir a 'perda' matemática, vamos avaliar a coerência cultural e o respeito aos protocolos da língua. Isso inclui a capacidade do modelo de (1) manter a riqueza de variações dialetais, em vez de colapsá-las para uma 'norma', (2) gerar trechos de narrativas que sejam reconhecidos como válidos pelos anciãos, e (3) utilizar termos sagrados ou contextuais de forma apropriada. O desempenho será comparado com o modelo original através de rodas de escuta e validação comunitária.",
        "Interestingness": 7,
        "Feasibility": 9,
        "Novelty": 4,
        "Decolonial_Impact": 9
    },
    {
        "Name": "transformer_tempo_espiral",
        "Title": "Repensando a Arquitetura Transformer com Posicionamento Cronotópico e Atenção Relacional",
        "Experiment": "Propor uma modificação fundamental na arquitetura do nanoGPT, substituindo o 'Positional Encoding' linear por um 'Embedding Cronotópico' co-criado. Esta nova camada não representará o tempo como uma sequência (1, 2, 3...), mas como uma espiral, utilizando funções periódicas aninhadas para modelar os ciclos (diários, lunares, sazonais, rituais) que estruturam a epistemologia indígena. Adicionalmente, o mecanismo de atenção será modificado para incorporar um 'viés relacional', onde a conexão entre tokens não é apenas aprendida estatisticamente, mas também informada por um grafo de conhecimento comunitário que expressa as relações intrínsecas entre seres, lugares e saberes. A avaliação focará na capacidade do modelo de gerar narrativas que respeitem a não-linearidade das histórias tradicionais (onde o passado ancestral é co-presente) e de manter a integridade das relações cosmológicas, algo a ser validado em oficinas com os mestres e mestras do saber.",
        "Interestingness": 10,
        "Feasibility": 6,
        "Novelty": 9,
        "Decolonial_Impact": 10
    },
    {
        "Name": "ecolocalizacao_narrativa_tematica",
        "Title": "Modelo de Linguagem com Ecolocalização Temática para Narrativas Orais",
        "Experiment": "Modificar a função 'forward' do modelo para incluir um sistema de mapeamento que correlacione cada narrativa a temas específicos da cultura local, como tradições, mitos e ensinamentos. Isso envolverá a criação de um vetor temático que integra a sequência de palavras e o contexto cultural associado. As saídas do modelo serão validadas em sessões de escuta com a comunidade, onde anciãos e narradores poderão avaliar a relevância cultural das narrativas geradas, permitindo ao modelo aprender a explorar e respeitar essas interconexões temáticas.",
        "Interestingness": 9,
        "Feasibility": 8,
        "Novelty": 9,
        "Decolonial_Impact": 8
    },
]

# Contextos culturais padrão
CULTURAL_CONTEXTS = ["sagrado", "cotidiano", "ritual", "ancestral", "comunitário", "pedagógico"]

def setup_environment():
    """Configura as variáveis de ambiente necessárias"""
    for key, env_var in API_KEYS.items():
        if env_var not in os.environ:
            print(f"Aviso: Variável de ambiente {env_var} não encontrada.")
    
def get_experiment_config():
    """Retorna a configuração padrão do experimento"""
    return DEFAULT_EXPERIMENT_CONFIG.copy()

def get_seed_ideas():
    """Retorna as ideias sementes decoloniais"""
    return SEED_IDEAS_DECOLONIAL.copy()
