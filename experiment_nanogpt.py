"""
Experimento nanoGPT - Tecelagem de Saberes
Modelo de linguagem baseado em Transformer adaptado para línguas de tradição oral
"""

import torch
import torch.nn as nn
from torch.nn import functional as F
import math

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

class CronotopicPositionalEmbedding(nn.Module):
    """
    Embedding posicional cronotópico que representa o tempo como espiral
    em vez de sequência linear, respeitando ciclos temporais indígenas
    """
    def __init__(self, d_model, max_seq_len=1024):
        super().__init__()
        self.d_model = d_model
        
        # Criar embeddings para diferentes escalas temporais
        pe = torch.zeros(max_seq_len, d_model)
        position = torch.arange(0, max_seq_len).unsqueeze(1).float()
        
        # Escalas temporais: diária, lunar, sazonal, ritual
        div_term_daily = torch.exp(torch.arange(0, d_model//4, 2).float() * 
                                  -(math.log(10000.0) / (d_model//4)))
        div_term_lunar = torch.exp(torch.arange(0, d_model//4, 2).float() * 
                                  -(math.log(10000.0) / (d_model//4))) * 28
        div_term_seasonal = torch.exp(torch.arange(0, d_model//4, 2).float() * 
                                     -(math.log(10000.0) / (d_model//4))) * 365
        div_term_ritual = torch.exp(torch.arange(0, d_model//4, 2).float() * 
                                   -(math.log(10000.0) / (d_model//4))) * 7
        
        # Aplicar funções seno e cosseno para cada escala
        pe[:, 0:d_model//4:2] = torch.sin(position * div_term_daily)
        pe[:, 1:d_model//4:2] = torch.cos(position * div_term_daily)
        pe[:, d_model//4:d_model//2:2] = torch.sin(position * div_term_lunar)
        pe[:, d_model//4+1:d_model//2:2] = torch.cos(position * div_term_lunar)
        pe[:, d_model//2:3*d_model//4:2] = torch.sin(position * div_term_seasonal)
        pe[:, d_model//2+1:3*d_model//4:2] = torch.cos(position * div_term_seasonal)
        pe[:, 3*d_model//4::2] = torch.sin(position * div_term_ritual)
        pe[:, 3*d_model//4+1::2] = torch.cos(position * div_term_ritual)
        
        self.register_buffer('pe', pe.unsqueeze(0))
    
    def forward(self, x):
        return x + self.pe[:, :x.size(1)]

class CulturalNormalization(nn.Module):
    """
    Camada de normalização cultural que ancora representações
    em contextos culturais específicos em vez de estatísticas globais
    """
    def __init__(self, d_model, cultural_contexts=None):
        super().__init__()
        self.d_model = d_model
        self.cultural_contexts = cultural_contexts or ["sagrado", "cotidiano", "ritual", "ancestral"]
        
        # Parâmetros aprendíveis para cada contexto cultural
        self.context_weights = nn.Parameter(torch.ones(len(self.cultural_contexts), d_model))
        self.context_biases = nn.Parameter(torch.zeros(len(self.cultural_contexts), d_model))
        
        # Classificador de contexto cultural
        self.context_classifier = nn.Linear(d_model, len(self.cultural_contexts))
        
    def forward(self, x, cultural_context_ids=None):
        if cultural_context_ids is None:
            # Inferir contexto cultural automaticamente
            context_logits = self.context_classifier(x.mean(dim=1))
            cultural_context_ids = torch.argmax(context_logits, dim=-1)
        
        # Aplicar normalização específica do contexto
        normalized = []
        for i, context_id in enumerate(cultural_context_ids):
            sample = x[i]
            weight = self.context_weights[context_id]
            bias = self.context_biases[context_id]
            
            # Normalização cultural em vez de estatística
            mean = sample.mean(dim=-1, keepdim=True)
            std = sample.std(dim=-1, keepdim=True) + 1e-5
            normalized_sample = (sample - mean) / std
            
            # Aplicar transformação cultural
            cultural_sample = normalized_sample * weight + bias
            normalized.append(cultural_sample)
        
        return torch.stack(normalized)

class RelationalAttention(nn.Module):
    """
    Mecanismo de atenção relacional que incorpora relações cosmológicas
    e conhecimento comunitário nas conexões entre tokens
    """
    def __init__(self, d_model, n_heads, relational_graph=None):
        super().__init__()
        self.d_model = d_model
        self.n_heads = n_heads
        self.head_dim = d_model // n_heads
        
        self.q_proj = nn.Linear(d_model, d_model)
        self.k_proj = nn.Linear(d_model, d_model)
        self.v_proj = nn.Linear(d_model, d_model)
        self.out_proj = nn.Linear(d_model, d_model)
        
        # Matriz de relações cosmológicas (a ser preenchida com conhecimento comunitário)
        if relational_graph is not None:
            self.register_buffer('relational_bias', relational_graph)
        else:
            # Grafo de exemplo com relações básicas
            self.relational_bias = nn.Parameter(torch.randn(1000, 1000) * 0.1)  # vocab_size x vocab_size
    
    def forward(self, x, mask=None):
        B, T, C = x.shape
        
        q = self.q_proj(x).view(B, T, self.n_heads, self.head_dim).transpose(1, 2)
        k = self.k_proj(x).view(B, T, self.n_heads, self.head_dim).transpose(1, 2)
        v = self.v_proj(x).view(B, T, self.n_heads, self.head_dim).transpose(1, 2)
        
        # Atenção padrão
        scores = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(self.head_dim)
        
        # Adicionar viés relacional baseado no conhecimento comunitário
        # (simplificado para demonstração)
        if hasattr(self, 'relational_bias') and T <= self.relational_bias.size(0):
            relational_scores = self.relational_bias[:T, :T].unsqueeze(0).unsqueeze(0)
            scores = scores + relational_scores
        
        if mask is not None:
            scores = scores.masked_fill(mask == 0, -1e9)
        
        attn_weights = F.softmax(scores, dim=-1)
        out = torch.matmul(attn_weights, v)
        
        out = out.transpose(1, 2).contiguous().view(B, T, C)
        return self.out_proj(out)

class DecolonialTransformerBlock(nn.Module):
    """
    Bloco Transformer modificado com componentes decoloniais
    """
    def __init__(self, d_model, n_heads, d_ff, cultural_contexts=None):
        super().__init__()
        self.cultural_norm1 = CulturalNormalization(d_model, cultural_contexts)
        self.relational_attn = RelationalAttention(d_model, n_heads)
        self.cultural_norm2 = CulturalNormalization(d_model, cultural_contexts)
        
        self.feed_forward = nn.Sequential(
            nn.Linear(d_model, d_ff),
            nn.GELU(),
            nn.Linear(d_ff, d_model)
        )
        
    def forward(self, x, cultural_context_ids=None, mask=None):
        # Primeira sublayer: atenção relacional
        norm1_out = self.cultural_norm1(x, cultural_context_ids)
        attn_out = self.relational_attn(norm1_out, mask)
        x = x + attn_out
        
        # Segunda sublayer: feed forward
        norm2_out = self.cultural_norm2(x, cultural_context_ids)
        ff_out = self.feed_forward(norm2_out)
        x = x + ff_out
        
        return x

class TecelagemDeSaberesModel(nn.Module):
    """
    Modelo principal de Tecelagem de Saberes
    Transformer modificado para línguas de tradição oral
    """
    def __init__(self, vocab_size, d_model=512, n_heads=8, n_layers=6, 
                 max_seq_len=1024, cultural_contexts=None):
        super().__init__()
        self.vocab_size = vocab_size
        self.d_model = d_model
        
        # Embeddings
        self.token_embedding = nn.Embedding(vocab_size, d_model)
        self.cronotopic_pos_embedding = CronotopicPositionalEmbedding(d_model, max_seq_len)
        
        # Layers do transformer
        self.layers = nn.ModuleList([
            DecolonialTransformerBlock(d_model, n_heads, d_model*4, cultural_contexts)
            for _ in range(n_layers)
        ])
        
        # Cabeça de saída
        self.final_norm = CulturalNormalization(d_model, cultural_contexts)
        self.lm_head = nn.Linear(d_model, vocab_size, bias=False)
        
        # Inicialização dos pesos
        self.apply(self._init_weights)
    
    def _init_weights(self, module):
        if isinstance(module, nn.Linear):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)
            if module.bias is not None:
                torch.nn.init.zeros_(module.bias)
        elif isinstance(module, nn.Embedding):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)
    
    def forward(self, idx, targets=None, cultural_context_ids=None):
        B, T = idx.shape
        
        # Embeddings
        tok_emb = self.token_embedding(idx)
        pos_emb = self.cronotopic_pos_embedding(tok_emb)
        x = tok_emb + pos_emb
        
        # Máscara causal
        mask = torch.tril(torch.ones(T, T, device=idx.device)).unsqueeze(0).unsqueeze(0)
        
        # Passar pelas camadas do transformer
        for layer in self.layers:
            x = layer(x, cultural_context_ids, mask)
        
        # Normalização final e projeção
        x = self.final_norm(x, cultural_context_ids)
        logits = self.lm_head(x)
        
        # Calcular loss se targets fornecidos
        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)), targets.view(-1))
        
        return logits, loss

def create_cultural_knowledge_graph(vocab, cultural_relations):
    """
    Cria um grafo de conhecimento cultural baseado em relações fornecidas pela comunidade
    
    Args:
        vocab: Vocabulário do modelo
        cultural_relations: Dicionário com relações culturais
        
    Returns:
        Tensor com matriz de relações
    """
    vocab_size = len(vocab)
    graph = torch.zeros(vocab_size, vocab_size)
    
    # Exemplo de relações (a serem preenchidas com conhecimento real da comunidade)
    for relation_type, relations in cultural_relations.items():
        for word1, word2, strength in relations:
            if word1 in vocab and word2 in vocab:
                idx1, idx2 = vocab[word1], vocab[word2]
                graph[idx1, idx2] = strength
                graph[idx2, idx1] = strength  # Relação simétrica
    
    return graph

# Exemplo de uso e teste
if __name__ == "__main__":
    # Parâmetros de exemplo
    vocab_size = 1000
    cultural_contexts = ["sagrado", "cotidiano", "ritual", "ancestral"]
    
    # Criar modelo
    model = TecelagemDeSaberesModel(
        vocab_size=vocab_size,
        d_model=256,
        n_heads=4,
        n_layers=4,
        cultural_contexts=cultural_contexts
    )
    
    # Dados de exemplo
    batch_size, seq_len = 2, 32
    input_ids = torch.randint(0, vocab_size, (batch_size, seq_len))
    targets = torch.randint(0, vocab_size, (batch_size, seq_len))
    
    # Forward pass
    logits, loss = model(input_ids, targets)
    print(f"Logits shape: {logits.shape}")
    print(f"Loss: {loss.item()}")
    
    print("Modelo de Tecelagem de Saberes criado com sucesso!")
    print("Pronto para ser treinado com narrativas da comunidade.")
