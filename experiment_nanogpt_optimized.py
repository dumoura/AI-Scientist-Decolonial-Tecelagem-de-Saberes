# nanoGPT Decolonial - Tecelagem de Saberes
# Arquitetura otimizada baseada no nanoGPT original com inovações decoloniais
# Combina eficiência computacional com respeito aos saberes ancestrais

import math
import inspect
from dataclasses import dataclass
from typing import Optional, List

import torch
import torch.nn as nn
from torch.nn import functional as F


@dataclass
class DecolonialGPTConfig:
    """Configuração do modelo decolonial baseada no GPTConfig original"""
    block_size: int = 1024
    vocab_size: int = 50304  # Padrão GPT-2, ajustável para línguas específicas
    n_layer: int = 12
    n_head: int = 12
    n_embd: int = 768
    dropout: float = 0.0
    bias: bool = True
    # Novos parâmetros decoloniais
    cultural_contexts: List[str] = None
    use_cronotopic_pe: bool = True
    use_cultural_norm: bool = True
    use_relational_attention: bool = True
    cultural_loss_weight: float = 0.1

    def __post_init__(self):
        if self.cultural_contexts is None:
            self.cultural_contexts = ["sagrado", "cotidiano", "ritual", "ancestral", "comunitário"]


class CulturalLayerNorm(nn.Module):
    """
    LayerNorm culturalmente contextualizada - mais eficiente que a versão anterior
    Combina normalização estatística com ancoragem cultural
    """
    def __init__(self, ndim: int, bias: bool, cultural_contexts: List[str]):
        super().__init__()
        self.ndim = ndim
        self.num_contexts = len(cultural_contexts)
        
        # Pesos e bias padrão (como LayerNorm tradicional)
        self.weight = nn.Parameter(torch.ones(ndim))
        self.bias = nn.Parameter(torch.zeros(ndim)) if bias else None
        
        # Parâmetros culturais - mais compactos que a versão anterior
        self.cultural_weights = nn.Parameter(torch.ones(self.num_contexts, ndim) * 0.1)
        self.cultural_bias = nn.Parameter(torch.zeros(self.num_contexts, ndim)) if bias else None
        
        # Classificador de contexto mais eficiente
        self.context_classifier = nn.Linear(ndim, self.num_contexts, bias=False)
        
    def forward(self, input: torch.Tensor, cultural_context_ids: Optional[torch.Tensor] = None):
        # Normalização padrão
        normalized = F.layer_norm(input, self.weight.shape, self.weight, self.bias, 1e-5)
        
        # Se contextos não fornecidos, inferir automaticamente
        if cultural_context_ids is None:
            # Classificação mais eficiente usando pooling
            pooled = input.mean(dim=1)  # (B, C)
            context_logits = self.context_classifier(pooled)  # (B, num_contexts)
            cultural_context_ids = torch.argmax(context_logits, dim=-1)  # (B,)
        
        # Aplicar transformação cultural de forma vetorizada
        B, T, C = normalized.shape
        cultural_weights = self.cultural_weights[cultural_context_ids]  # (B, C)
        if self.cultural_bias is not None:
            cultural_bias = self.cultural_bias[cultural_context_ids]  # (B, C)
        else:
            cultural_bias = 0
            
        # Broadcasting para aplicar transformação cultural
        cultural_weights = cultural_weights.unsqueeze(1)  # (B, 1, C)
        cultural_bias = cultural_bias.unsqueeze(1) if self.cultural_bias is not None else 0
        
        return normalized + normalized * cultural_weights + cultural_bias


class CronotopicPositionalEmbedding(nn.Module):
    """
    Embedding posicional cronotópico otimizado
    Representa tempo como espiral respeitando ciclos temporais indígenas
    """
    def __init__(self, n_embd: int, block_size: int):
        super().__init__()
        self.n_embd = n_embd
        
        # Criar embeddings para diferentes escalas temporais de forma mais eficiente
        pe = torch.zeros(block_size, n_embd)
        position = torch.arange(0, block_size, dtype=torch.float).unsqueeze(1)
        
        # Divisão mais equilibrada para diferentes escalas temporais
        quarter = n_embd // 4
        
        # Escalas temporais: diária (rápida), semanal, lunar, sazonal
        div_terms = []
        for scale in [1, 7, 28, 365]:  # dias, semanas, meses lunares, anos
            div_term = torch.exp(torch.arange(0, quarter, 2, dtype=torch.float) * 
                               -(math.log(10000.0) / quarter)) * scale
            div_terms.append(div_term)
        
        # Aplicar funções trigonométricas para cada escala
        for i, div_term in enumerate(div_terms):
            start_idx = i * quarter
            end_idx = start_idx + quarter
            
            pe[:, start_idx:end_idx:2] = torch.sin(position * div_term)
            pe[:, start_idx+1:end_idx:2] = torch.cos(position * div_term)
        
        self.register_buffer('pe', pe)
    
    def forward(self, pos: torch.Tensor):
        return self.pe[pos]


class RelationalCausalSelfAttention(nn.Module):
    """
    Atenção causal com viés relacional - baseada na CausalSelfAttention do nanoGPT
    Incorpora conhecimento cosmológico de forma eficiente
    """
    def __init__(self, config: DecolonialGPTConfig):
        super().__init__()
        assert config.n_embd % config.n_head == 0
        
        # Projeções padrão do nanoGPT
        self.c_attn = nn.Linear(config.n_embd, 3 * config.n_embd, bias=config.bias)
        self.c_proj = nn.Linear(config.n_embd, config.n_embd, bias=config.bias)
        
        # Regularização
        self.attn_dropout = nn.Dropout(config.dropout)
        self.resid_dropout = nn.Dropout(config.dropout)
        self.n_head = config.n_head
        self.n_embd = config.n_embd
        self.dropout = config.dropout
        
        # Flash attention support
        self.flash = hasattr(torch.nn.functional, 'scaled_dot_product_attention')
        if not self.flash:
            self.register_buffer("bias", torch.tril(torch.ones(config.block_size, config.block_size))
                               .view(1, 1, config.block_size, config.block_size))
        
        # Viés relacional - mais compacto que a versão anterior
        if config.use_relational_attention:
            # Usar uma matriz menor e mais eficiente
            self.relational_bias = nn.Parameter(
                torch.randn(config.block_size, config.block_size) * 0.02
            )
        else:
            self.relational_bias = None
    
    def forward(self, x: torch.Tensor):
        B, T, C = x.size()
        
        # Calcular q, k, v como no nanoGPT original
        q, k, v = self.c_attn(x).split(self.n_embd, dim=2)
        k = k.view(B, T, self.n_head, C // self.n_head).transpose(1, 2)
        q = q.view(B, T, self.n_head, C // self.n_head).transpose(1, 2)
        v = v.view(B, T, self.n_head, C // self.n_head).transpose(1, 2)
        
        # Atenção com viés relacional
        if self.flash:
            # Usar Flash Attention com modificação para viés relacional
            if self.relational_bias is not None:
                # Adicionar viés relacional de forma eficiente
                attn_bias = self.relational_bias[:T, :T].unsqueeze(0).unsqueeze(0)
                # Flash attention com bias customizado
                y = torch.nn.functional.scaled_dot_product_attention(
                    q, k, v, 
                    attn_mask=attn_bias,
                    dropout_p=self.dropout if self.training else 0,
                    is_causal=True
                )
            else:
                y = torch.nn.functional.scaled_dot_product_attention(
                    q, k, v,
                    attn_mask=None,
                    dropout_p=self.dropout if self.training else 0,
                    is_causal=True
                )
        else:
            # Implementação manual com viés relacional
            att = (q @ k.transpose(-2, -1)) * (1.0 / math.sqrt(k.size(-1)))
            att = att.masked_fill(self.bias[:, :, :T, :T] == 0, float('-inf'))
            
            # Adicionar viés relacional se disponível
            if self.relational_bias is not None:
                relational_scores = self.relational_bias[:T, :T].unsqueeze(0).unsqueeze(0)
                att = att + relational_scores
                
            att = F.softmax(att, dim=-1)
            att = self.attn_dropout(att)
            y = att @ v
        
        y = y.transpose(1, 2).contiguous().view(B, T, C)
        y = self.resid_dropout(self.c_proj(y))
        return y


class DecolonialMLP(nn.Module):
    """MLP com possível modificação cultural - baseado no MLP do nanoGPT"""
    def __init__(self, config: DecolonialGPTConfig):
        super().__init__()
        self.c_fc = nn.Linear(config.n_embd, 4 * config.n_embd, bias=config.bias)
        self.gelu = nn.GELU()
        self.c_proj = nn.Linear(4 * config.n_embd, config.n_embd, bias=config.bias)
        self.dropout = nn.Dropout(config.dropout)
    
    def forward(self, x: torch.Tensor):
        x = self.c_fc(x)
        x = self.gelu(x)
        x = self.c_proj(x)
        x = self.dropout(x)
        return x


class DecolonialBlock(nn.Module):
    """Bloco Transformer decolonial - baseado no Block do nanoGPT"""
    def __init__(self, config: DecolonialGPTConfig):
        super().__init__()
        if config.use_cultural_norm:
            self.ln_1 = CulturalLayerNorm(config.n_embd, config.bias, config.cultural_contexts)
            self.ln_2 = CulturalLayerNorm(config.n_embd, config.bias, config.cultural_contexts)
        else:
            # Fallback para LayerNorm padrão se não usar normalização cultural
            class StandardLayerNorm(nn.Module):
                def __init__(self, ndim, bias):
                    super().__init__()
                    self.weight = nn.Parameter(torch.ones(ndim))
                    self.bias = nn.Parameter(torch.zeros(ndim)) if bias else None
                def forward(self, input, cultural_context_ids=None):
                    return F.layer_norm(input, self.weight.shape, self.weight, self.bias, 1e-5)
            
            self.ln_1 = StandardLayerNorm(config.n_embd, config.bias)
            self.ln_2 = StandardLayerNorm(config.n_embd, config.bias)
            
        self.attn = RelationalCausalSelfAttention(config)
        self.mlp = DecolonialMLP(config)
        self.use_cultural_norm = config.use_cultural_norm
    
    def forward(self, x: torch.Tensor, cultural_context_ids: Optional[torch.Tensor] = None):
        if self.use_cultural_norm:
            x = x + self.attn(self.ln_1(x, cultural_context_ids))
            x = x + self.mlp(self.ln_2(x, cultural_context_ids))
        else:
            x = x + self.attn(self.ln_1(x))
            x = x + self.mlp(self.ln_2(x))
        return x


class DecolonialGPT(nn.Module):
    """
    Modelo principal - nanoGPT com modificações decoloniais
    Mantém compatibilidade com a arquitetura original
    """
    def __init__(self, config: DecolonialGPTConfig):
        super().__init__()
        assert config.vocab_size is not None
        assert config.block_size is not None
        self.config = config
        
        # Transformer core - similar ao nanoGPT original
        if config.use_cronotopic_pe:
            pos_emb = CronotopicPositionalEmbedding(config.n_embd, config.block_size)
        else:
            pos_emb = nn.Embedding(config.block_size, config.n_embd)
            
        if config.use_cultural_norm:
            ln_f = CulturalLayerNorm(config.n_embd, config.bias, config.cultural_contexts)
        else:
            class StandardLayerNorm(nn.Module):
                def __init__(self, ndim, bias):
                    super().__init__()
                    self.weight = nn.Parameter(torch.ones(ndim))
                    self.bias = nn.Parameter(torch.zeros(ndim)) if bias else None
                def forward(self, input, cultural_context_ids=None):
                    return F.layer_norm(input, self.weight.shape, self.weight, self.bias, 1e-5)
            ln_f = StandardLayerNorm(config.n_embd, config.bias)
            
        self.transformer = nn.ModuleDict(dict(
            wte=nn.Embedding(config.vocab_size, config.n_embd),
            wpe=pos_emb,
            drop=nn.Dropout(config.dropout),
            h=nn.ModuleList([DecolonialBlock(config) for _ in range(config.n_layer)]),
            ln_f=ln_f,
        ))
        self.lm_head = nn.Linear(config.n_embd, config.vocab_size, bias=False)
        
        # Weight tying como no nanoGPT original
        self.transformer.wte.weight = self.lm_head.weight
        
        # Inicialização como no nanoGPT original
        self.apply(self._init_weights)
        for pn, p in self.named_parameters():
            if pn.endswith('c_proj.weight'):
                torch.nn.init.normal_(p, mean=0.0, std=0.02/math.sqrt(2 * config.n_layer))
        
        print(f"Modelo Decolonial inicializado com {self.get_num_params()/1e6:.2f}M parâmetros")
    
    def get_num_params(self, non_embedding=True):
        """Conta parâmetros como no nanoGPT original"""
        n_params = sum(p.numel() for p in self.parameters())
        if non_embedding and hasattr(self.transformer.wpe, 'weight'):
            n_params -= self.transformer.wpe.weight.numel()
        return n_params
    
    def _init_weights(self, module):
        """Inicialização como no nanoGPT original"""
        if isinstance(module, nn.Linear):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)
            if module.bias is not None:
                torch.nn.init.zeros_(module.bias)
        elif isinstance(module, nn.Embedding):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)
    
    def forward(self, idx: torch.Tensor, targets: Optional[torch.Tensor] = None, 
                cultural_context_ids: Optional[torch.Tensor] = None):
        device = idx.device
        b, t = idx.size()
        assert t <= self.config.block_size, f"Sequência muito longa: {t} > {self.config.block_size}"
        
        pos = torch.arange(0, t, dtype=torch.long, device=device)
        
        # Forward pass
        tok_emb = self.transformer.wte(idx)
        if self.config.use_cronotopic_pe:
            pos_emb = self.transformer.wpe(pos)
        else:
            pos_emb = self.transformer.wpe(pos)
            
        x = self.transformer.drop(tok_emb + pos_emb)
        
        for block in self.transformer.h:
            if self.config.use_cultural_norm:
                x = block(x, cultural_context_ids)
            else:
                x = block(x)
        
        if self.config.use_cultural_norm:
            x = self.transformer.ln_f(x, cultural_context_ids)
        else:
            x = self.transformer.ln_f(x)
        
        if targets is not None:
            logits = self.lm_head(x)
            loss = F.cross_entropy(logits.view(-1, logits.size(-1)), targets.view(-1), ignore_index=-1)
        else:
            logits = self.lm_head(x[:, [-1], :])
            loss = None
            
        return logits, loss
    
    def crop_block_size(self, block_size):
        """Reduz block size como no nanoGPT original"""
        assert block_size <= self.config.block_size
        self.config.block_size = block_size
        if hasattr(self.transformer.wpe, 'weight'):
            self.transformer.wpe.weight = nn.Parameter(self.transformer.wpe.weight[:block_size])
        for block in self.transformer.h:
            if hasattr(block.attn, 'bias'):
                block.attn.bias = block.attn.bias[:, :, :block_size, :block_size]
    
    def configure_optimizers(self, weight_decay, learning_rate, betas, device_type):
        """Configuração do otimizador como no nanoGPT original"""
        param_dict = {pn: p for pn, p in self.named_parameters() if p.requires_grad}
        decay_params = [p for n, p in param_dict.items() if p.dim() >= 2]
        nodecay_params = [p for n, p in param_dict.items() if p.dim() < 2]
        optim_groups = [
            {'params': decay_params, 'weight_decay': weight_decay},
            {'params': nodecay_params, 'weight_decay': 0.0}
        ]
        
        fused_available = 'fused' in inspect.signature(torch.optim.AdamW).parameters
        use_fused = fused_available and device_type == 'cuda'
        extra_args = dict(fused=True) if use_fused else dict()
        optimizer = torch.optim.AdamW(optim_groups, lr=learning_rate, betas=betas, **extra_args)
        
        return optimizer
    
    @torch.no_grad()
    def generate(self, idx, max_new_tokens, temperature=1.0, top_k=None, 
                 cultural_context_ids=None):
        """
        Geração de texto com contexto cultural
        Baseado no método generate do nanoGPT original
        """
        for _ in range(max_new_tokens):
            idx_cond = idx if idx.size(1) <= self.config.block_size else idx[:, -self.config.block_size:]
            logits, _ = self(idx_cond, cultural_context_ids=cultural_context_ids)
            logits = logits[:, -1, :] / temperature
            if top_k is not None:
                v, _ = torch.topk(logits, min(top_k, logits.size(-1)))
                logits[logits < v[:, [-1]]] = -float('Inf')
            probs = F.softmax(logits, dim=-1)
            idx_next = torch.multinomial(probs, num_samples=1)
            idx = torch.cat((idx, idx_next), dim=1)
        return idx


def create_cultural_knowledge_graph(vocab_size: int, cultural_relations: dict):
    """
    Cria grafo de conhecimento cultural mais eficiente
    """
    graph = torch.zeros(vocab_size, vocab_size)
    for relation_type, relations in cultural_relations.items():
        for word1_id, word2_id, strength in relations:
            if 0 <= word1_id < vocab_size and 0 <= word2_id < vocab_size:
                graph[word1_id, word2_id] = strength
                graph[word2_id, word1_id] = strength  # Relação simétrica
    return graph


# Exemplo de uso otimizado
if __name__ == "__main__":
    # Configuração para experimento
    config = DecolonialGPTConfig(
        block_size=256,
        vocab_size=1000,
        n_layer=6,
        n_head=6,
        n_embd=384,
        dropout=0.1,
        cultural_contexts=["sagrado", "cotidiano", "ritual", "ancestral"],
        use_cronotopic_pe=True,
        use_cultural_norm=True,
        use_relational_attention=True
    )
    
    model = DecolonialGPT(config)
    
    # Teste básico
    batch_size, seq_len = 2, 32
    input_ids = torch.randint(0, config.vocab_size, (batch_size, seq_len))
    targets = torch.randint(0, config.vocab_size, (batch_size, seq_len))
    
    logits, loss = model(input_ids, targets)
    print(f"Logits shape: {logits.shape}")
    print(f"Loss: {loss.item():.4f}")
    print("Modelo Decolonial pronto para treinamento!")
