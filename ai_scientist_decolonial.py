"""
AI Scientist Decolonial - Um Sistema de Descoberta Científica Automatizada
Inspirado no trabalho da Sakana AI, remixado para uma perspectiva decolonial

Este módulo implementa um sistema de IA que gera ideias de pesquisa científica
com foco na decolonialidade, respeitando saberes ancestrais e práticas comunitárias.
"""

import os
import json
import re
import time
from typing import List, Dict, Union

import anthropic
import backoff
import openai
import google.generativeai as genai
import requests
from google.generativeai.types import GenerationConfig

# Constantes e modelos disponíveis
MAX_NUM_TOKENS = 4096

AVAILABLE_LLMS = [
    # Modelos Anthropic
    "claude-3-5-sonnet-20240620",
    # Modelos OpenAI
    "gpt-4o-mini",
    "gpt-4o",
    # Modelos OpenRouter
    "llama3.1-405b",
    # Modelos Anthropic via Amazon Bedrock
    "bedrock/anthropic.claude-3-sonnet-20240229-v1:0",
    "bedrock/anthropic.claude-3-5-sonnet-20240620-v1:0",
    # Modelos Anthropic via Vertex AI
    "vertex_ai/claude-3-opus@20240229",
    "vertex_ai/claude-3-5-sonnet@20240620",
    # Modelos DeepSeek
    "deepseek-chat",
    "deepseek-coder",
    "deepseek-reasoner",
    # Modelos Google Gemini
    "gemini-1.5-flash",
    "gemini-1.5-pro",
]

# Decorador de backoff para lidar com erros de API
def on_backoff_llm(details):
    print(
        f"Backing off {details['wait']:0.1f}s após {details['tries']} tentativas "
        f"chamando {details['target'].__name__} devido a {details['exception']}"
    )

@backoff.on_exception(
    backoff.expo,
    (openai.RateLimitError, openai.APITimeoutError, anthropic.APIError),
    on_backoff=on_backoff_llm
)
def get_response_from_llm(
        msg,
        client,
        model,
        system_message,
        print_debug=False,
        msg_history=None,
        temperature=0.75,
):
    """
    Função principal para obter resposta de diferentes modelos de linguagem
    com perspectiva decolonial integrada nos prompts do sistema.
    """
    if msg_history is None:
        msg_history = []

    if "claude" in model:
        # Lógica para modelos Claude
        new_msg_history = msg_history + [{"role": "user", "content": [{"type": "text", "text": msg}]}]
        response = client.messages.create(
            model=model,
            max_tokens=MAX_NUM_TOKENS,
            temperature=temperature,
            system=system_message,
            messages=new_msg_history,
        )
        content = response.content[0].text
        new_msg_history.append({"role": "assistant", "content": [{"type": "text", "text": content}]})
    elif 'gpt' in model or 'gemini' in model or 'deepseek' in model or 'llama' in model or 'o1' in model or 'o3' in model:
        # Lógica para modelos compatíveis com a API OpenAI
        new_msg_history = msg_history + [{"role": "user", "content": msg}]
        messages = [{"role": "system", "content": system_message}] + new_msg_history
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=MAX_NUM_TOKENS,
            n=1,
            stop=None,
            seed=0,
        )
        content = response.choices[0].message.content
        new_msg_history.append({"role": "assistant", "content": content})
    else:
        raise ValueError(f"Modelo {model} não suportado.")

    if print_debug:
        print("\n" + "*" * 20 + " LLM START " + "*" * 20)
        for j, message in enumerate(new_msg_history):
            print(f'{j}, {message["role"]}: {message["content"]}')
        print("*" * 21 + " LLM END " + "*" * 21 + "\n")

    return content, new_msg_history

def extract_json_between_markers(llm_output):
    """Extrai JSON entre marcadores de código"""
    json_pattern = r"```json(.*?)```"
    matches = re.findall(json_pattern, llm_output, re.DOTALL)
    if not matches:
        return None
    for json_string in matches:
        try:
            return json.loads(json_string.strip())
        except json.JSONDecodeError:
            continue
    return None

def create_client(model):
    """Cria cliente apropriado para cada modelo de IA"""
    if model.startswith("claude-"):
        print(f"Usando API Anthropic com modelo {model}.")
        return anthropic.Anthropic(), model
    elif model.startswith("bedrock") and "claude" in model:
        client_model = model.split("/")[-1]
        print(f"Usando Amazon Bedrock com modelo {client_model}.")
        return anthropic.AnthropicBedrock(), client_model
    elif model.startswith("vertex_ai") and "claude" in model:
        client_model = model.split("/")[-1]
        print(f"Usando Vertex AI com modelo {client_model}.")
        return anthropic.AnthropicVertex(), client_model
    elif 'gpt' in model or "o1" in model or "o3" in model:
        print(f"Usando API OpenAI com modelo {model}.")
        return openai.OpenAI(), model
    elif model in ["deepseek-chat", "deepseek-reasoner", "deepseek-coder"]:
        print(f"Usando API DeepSeek (via endpoint OpenAI) com {model}.")
        return openai.OpenAI(api_key=os.environ["DEEPSEEK_API_KEY"], base_url="https://api.deepseek.com"), model
    elif model == "llama3.1-405b":
        print(f"Usando OpenRouter (via endpoint OpenAI) com {model}.")
        return openai.OpenAI(api_key=os.environ["OPENROUTER_API_KEY"], base_url="https://openrouter.ai/api/v1"), "meta-llama/llama-3.1-405b-instruct"
    elif "gemini" in model:
        print(f"Usando API Gemini (via endpoint OpenAI) com {model}.")
        return openai.OpenAI(api_key=os.environ["GEMINI_API_KEY"], base_url="https://generativelanguage.googleapis.com/v1beta/openai"), f"models/{model}"
    else:
        raise ValueError(f"Modelo {model} não suportado.")
