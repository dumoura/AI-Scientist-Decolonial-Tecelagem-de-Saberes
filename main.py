#!/usr/bin/env python3
"""
Script principal para executar o AI Scientist Decolonial
Tecelagem de Saberes - Sistema de descoberta científica com perspectiva decolonial
"""

import os
import json
import argparse
from pathlib import Path

from ai_scientist_decolonial import create_client
from idea_generation import generate_ideas
from novelty_checker import check_idea_novelty
from config import get_experiment_config, get_seed_ideas, setup_environment, CULTURAL_CONTEXTS

def setup_experiment_directory(experiment_name):
    """
    Cria a estrutura de diretórios para o experimento
    """
    base_dir = Path("templates") / experiment_name
    results_dir = Path("results") / experiment_name
    
    base_dir.mkdir(parents=True, exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)
    
    return base_dir, results_dir

def create_experiment_files(base_dir, config):
    """
    Cria os arquivos necessários para o experimento
    """
    # Arquivo de prompt
    prompt_content = {
        "system": config["system_prompt"],
        "task_description": config["task_description"]
    }
    
    with open(base_dir / "prompt.json", "w", encoding='utf-8') as f:
        json.dump(prompt_content, f, indent=4, ensure_ascii=False)
    
    # Ideias sementes
    seed_ideas = get_seed_ideas()
    with open(base_dir / "seed_ideas.json", "w", encoding='utf-8') as f:
        json.dump(seed_ideas, f, indent=4, ensure_ascii=False)
    
    # Código do experimento
    experiment_code = '''
"""
Experimento de Tecelagem de Saberes
Modelo de linguagem decolonial para línguas de tradição oral
"""

import torch
import torch.nn as nn
from torch.nn import functional as F

class BigramLanguageModel(nn.Module):
    """
    Modelo de linguagem bigrama simples para experimentação inicial
    """
    def __init__(self, vocab_size):
        super().__init__()
        self.token_embedding_table = nn.Embedding(vocab_size, vocab_size)

    def forward(self, idx, targets=None):
        logits = self.token_embedding_table(idx)
        if targets is None:
            loss = None
        else:
            B, T, C = logits.shape
            logits = logits.view(B*T, C)
            targets = targets.view(B*T)
            loss = F.cross_entropy(logits, targets)
        return logits, loss

# Exemplo de uso
if __name__ == "__main__":
    vocab_size = 1000
    model = BigramLanguageModel(vocab_size)
    
    # Dados de exemplo
    batch_size, seq_len = 2, 32
    input_ids = torch.randint(0, vocab_size, (batch_size, seq_len))
    targets = torch.randint(0, vocab_size, (batch_size, seq_len))
    
    # Forward pass
    logits, loss = model(input_ids, targets)
    print(f"Logits shape: {logits.shape}")
    print(f"Loss: {loss.item()}")
'''
    
    with open(base_dir / "experiment.py", "w", encoding='utf-8') as f:
        f.write(experiment_code)

def main():
    """
    Função principal do AI Scientist Decolonial
    """
    parser = argparse.ArgumentParser(
        description="AI Scientist Decolonial - Sistema de descoberta científica com perspectiva decolonial"
    )
    
    parser.add_argument("--experiment-name", default="nanoGPT_TecelagemDeSaberes",
                       help="Nome do experimento")
    parser.add_argument("--model", default="gpt-4o-mini", 
                       help="Modelo de IA a ser usado")
    parser.add_argument("--max-generations", type=int, default=5,
                       help="Número máximo de ideias a gerar")
    parser.add_argument("--num-reflections", type=int, default=3,
                       help="Número de reflexões por ideia")
    parser.add_argument("--skip-generation", action="store_true",
                       help="Pular geração de ideias e carregar existentes")
    parser.add_argument("--skip-novelty", action="store_true",
                       help="Pular verificação de novidade")
    parser.add_argument("--setup-only", action="store_true",
                       help="Apenas configurar diretórios e arquivos")
    
    args = parser.parse_args()
    
    print("🌍 AI Scientist Decolonial - Tecelagem de Saberes")
    print("=" * 50)
    
    # Configurar ambiente
    setup_environment()
    
    # Configurar experimento
    config = get_experiment_config()
    config.update({
        "experiment_name": args.experiment_name,
        "model_name": args.model,
        "max_num_generations": args.max_generations,
        "num_reflections": args.num_reflections,
    })
    
    # Criar diretórios
    print(f"📁 Configurando experimento: {args.experiment_name}")
    base_dir, results_dir = setup_experiment_directory(args.experiment_name)
    create_experiment_files(base_dir, config)
    
    if args.setup_only:
        print(f"✅ Estrutura criada em: {base_dir}")
        return
    
    try:
        # Criar cliente de IA
        print(f"🤖 Iniciando cliente para modelo: {args.model}")
        client, client_model = create_client(args.model)
        
        # Gerar ideias decoloniais
        print("\n🌱 INICIANDO GERAÇÃO DE IDEIAS DECOLONIAIS")
        print("-" * 40)
        ideas = generate_ideas(
            base_dir=str(base_dir),
            client=client,
            model=client_model,
            skip_generation=args.skip_generation,
            max_num_generations=args.max_generations,
            num_reflections=args.num_reflections,
        )
        
        print(f"\n📊 Total de {len(ideas)} ideias geradas/carregadas")
        
        # Mostrar resumo das ideias
        for i, idea in enumerate(ideas):
            print(f"\n{i+1}. {idea.get('Title', 'Sem Título')}")
            print(f"   Interessante: {idea.get('Interestingness', 'N/A')}/10")
            print(f"   Viabilidade: {idea.get('Feasibility', 'N/A')}/10") 
            print(f"   Novidade: {idea.get('Novelty', 'N/A')}/10")
            if 'Decolonial_Impact' in idea:
                print(f"   Impacto Decolonial: {idea.get('Decolonial_Impact', 'N/A')}/10")
        
        # Verificar novidade
        if not args.skip_novelty:
            print("\n🔍 INICIANDO VERIFICAÇÃO DE NOVIDADE")
            print("-" * 40)
            ideas = check_idea_novelty(
                ideas,
                base_dir=str(base_dir),
                client=client,
                model=client_model,
            )
            
            print("\n📋 RESULTADOS FINAIS:")
            print("-" * 20)
            for i, idea in enumerate(ideas):
                status = "✅ NOVA" if idea.get('novel', False) else "❌ NÃO NOVA"
                print(f"{i+1}. {idea.get('Title', 'Sem Título')} - {status}")
        
        # Salvar resultados
        results_file = results_dir / "ideias_finais.json"
        with open(results_file, "w", encoding='utf-8') as f:
            json.dump(ideas, f, indent=4, ensure_ascii=False)
        
        print(f"\n💾 Resultados salvos em: {results_file}")
        print("\n🎉 Processo concluído com sucesso!")
        print("\n🌟 Lembre-se: O objetivo não é apenas gerar ideias,")
        print("    mas fortalecer comunidades e saberes ancestrais.")
        
    except Exception as e:
        print(f"\n❌ Erro durante a execução: {e}")
        print("\n🔧 Verifique se suas chaves de API estão configuradas corretamente.")
        print("    Use 'export OPENAI_API_KEY=sua_chave' etc.")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
