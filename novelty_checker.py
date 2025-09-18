"""
Módulo de Verificação de Novidade com Perspectiva Decolonial
Verifica se ideias de pesquisa são novas considerando também literatura do Sul Global
"""

import os
import json
import time
import requests
import backoff
from typing import List, Dict, Union
from ai_scientist_decolonial import get_response_from_llm, extract_json_between_markers

novelty_system_msg = """Você é um pesquisador de doutorado em IA decolonial que deseja publicar um artigo que contribuirá significativamente para a área.
Você é um pesquisador, cuja responsabilidade é garantir que as tecnologias não repitam as violências epistêmicas do passado.
Sua tarefa não é só provar a 'novidade' para uma publicação, mas sim praticar os princípios eticamente.

Você irá consultar a literatura acadêmica e outras fontes de saber para aprender com experiências passadas e prever possíveis impactos de sua ideia.
Garanta que a contribuição da ideia seja, acima de tudo, ética e que respeite os saberes ancestrais.

Considere também:
- Literatura do Sul Global e perspectivas decoloniais
- Trabalhos de comunidades indígenas e tradicionais
- Pesquisas que questionam hegemonias epistêmicas
- Estudos críticos de tecnologia e sociedade

Você tem uma ideia e quer verificar se ela é nova ou não. Ou seja, que não se sobreponha significativamente à literatura existente ou que já tenha sido bem explorada.
Seja um crítico rigoroso da novidade, garanta que haja uma contribuição suficiente na ideia para um novo artigo de conferência ou workshop.

Você terá acesso à API do Semantic Scholar, que pode usar para pesquisar a literatura e encontrar artigos relevantes para ajudá-lo a tomar sua decisão.
Os 10 principais resultados para qualquer consulta de pesquisa serão apresentados a você com os resumos.

Você terá {num_rounds} rodadas para decidir sobre o artigo, mas não precisa usar todas.
Em qualquer rodada, você pode sair mais cedo e decidir sobre a novidade da ideia.
Decida que uma ideia de artigo é nova se, após pesquisa suficiente, você não encontrou um artigo que se sobreponha significativamente à sua ideia.
Decida que uma ideia de artigo não é nova, se você encontrou um artigo que se sobrepõe significativamente à sua ideia.

{task_description}
<experiment.py>
{code}
</experiment.py>
"""

novelty_prompt = '''Rodada {current_round}/{num_rounds}.
Você tem esta ideia:

"""
{idea}
"""

Os resultados da última consulta são (vazios na primeira rodada):
"""
{last_query_results}
"""

Responda no seguinte formato:

THOUGHT:
<THOUGHT>

RESPONSE:
```json
<JSON>
```
Em <THOUGHT>, primeiro raciocine brevemente sobre a ideia e identifique qualquer consulta que possa ajudá-lo a tomar sua decisão.
Considere tanto a literatura mainstream quanto perspectivas decoloniais e do Sul Global.
Se você já tomou sua decisão, adicione "Decisão tomada: nova." ou "Decisão tomada: não nova." aos seus pensamentos.

Em <JSON>, responda em formato JSON com APENAS o seguinte campo:
- "Query": Uma consulta de pesquisa opcional para pesquisar a literatura (por exemplo, "decolonial AI indigenous languages" ou "postcolonial computing"). Você deve fazer uma consulta se não tiver decidido nesta rodada.

Uma consulta funcionará melhor se você conseguir se lembrar do nome exato do artigo que está procurando ou dos autores.
Este JSON será analisado automaticamente, portanto, garanta que o formato seja preciso.
'''

def on_backoff_search(details):
    print(
        f"Backing off {details['wait']:0.1f}s após {details['tries']} tentativas "
        f"chamando {details['target'].__name__} em {time.strftime('%X')}"
    )

@backoff.on_exception(backoff.expo, requests.exceptions.HTTPError, on_backoff=on_backoff_search)
def search_for_papers(query, result_limit=10, engine="semanticscholar") -> Union[None, List[Dict]]:
    """
    Busca artigos acadêmicos usando diferentes APIs
    
    Args:
        query: Consulta de busca
        result_limit: Número máximo de resultados
        engine: Mecanismo de busca ("semanticscholar" ou "openalex")
    
    Returns:
        Lista de artigos encontrados ou None
    """
    if not query:
        return None
    
    if engine == "semanticscholar":
        rsp = requests.get(
            "https://api.semanticscholar.org/graph/v1/paper/search",
            headers={"X-API-KEY": os.getenv("S2_API_KEY", "")},
            params={"query": query, "limit": result_limit, "fields": "title,authors,venue,year,abstract,citationCount"},
        )
        rsp.raise_for_status()
        results = rsp.json()
        time.sleep(1) # Respeitar limites de taxa
        return results.get("data")
    elif engine == "openalex":
        import pyalex
        pyalex.config.email = os.getenv("OPENALEX_MAIL_ADDRESS", "user@example.com")
        works = pyalex.Works().search(query).get(per_page=result_limit)
        papers = []
        for work in works:
            authors = [a["author"]["display_name"] for a in work.get("authorships", [])]
            venue = work.get("primary_location", {}).get("source", {}).get("display_name", "Desconhecido")
            papers.append({
                "title": work.get("title"),
                "authors": " e ".join(authors),
                "venue": venue,
                "year": work.get("publication_year"),
                "abstract": work.get("abstract"),
                "citationCount": work.get("cited_by_count"),
            })
        return papers
    raise NotImplementedError(f"{engine=} não suportado!")

def check_idea_novelty(
        ideas,
        base_dir,
        client,
        model,
        max_num_iterations=10,
        engine="semanticscholar",
):
    """
    Verifica a novidade de ideias de pesquisa consultando literatura acadêmica
    
    Args:
        ideas: Lista de ideias para verificar
        base_dir: Diretório base com arquivos de configuração
        client: Cliente da API do modelo de linguagem
        model: Nome do modelo a ser usado
        max_num_iterations: Número máximo de iterações de busca
        engine: Mecanismo de busca a ser usado
    
    Returns:
        Lista de ideias com campo 'novel' adicionado
    """
    with open(os.path.join(base_dir, "experiment.py"), "r", encoding='utf-8') as f:
        code = f.read()
    with open(os.path.join(base_dir, "prompt.json"), "r", encoding='utf-8') as f:
        prompt = json.load(f)
        task_description = prompt["task_description"]

    for idx, idea in enumerate(ideas):
        if "novel" in idea:
            print(f"Pulando ideia {idx}, já verificada.")
            continue

        print(f"\nVerificando novidade da ideia {idx}: {idea.get('Name', 'Sem Nome')}")
        novel = False
        msg_history = []
        papers_str = "Nenhum resultado ainda."

        for j in range(max_num_iterations):
            try:
                text, msg_history = get_response_from_llm(
                    novelty_prompt.format(
                        current_round=j + 1, num_rounds=max_num_iterations,
                        idea=json.dumps(idea, indent=2, ensure_ascii=False), last_query_results=papers_str,
                    ),
                    client=client, model=model,
                    system_message=novelty_system_msg.format(
                        num_rounds=max_num_iterations,
                        task_description=task_description, code=code,
                    ), msg_history=msg_history,
                )

                if "decisão tomada: nova" in text.lower():
                    print(f"Decisão: NOVA após a rodada {j+1}")
                    novel = True
                    break
                if "decisão tomada: não nova" in text.lower():
                    print(f"Decisão: NÃO NOVA após a rodada {j+1}")
                    novel = False
                    break

                json_output = extract_json_between_markers(text)
                if not json_output or "Query" not in json_output or not json_output["Query"]:
                    print("Nenhuma consulta válida encontrada, encerrando a verificação de novidade.")
                    break

                query = json_output["Query"]
                print(f"Pesquisando por: '{query}'")
                papers = search_for_papers(query, result_limit=10, engine=engine)

                if not papers:
                    papers_str = "Nenhum artigo encontrado."
                else:
                    paper_strings = []
                    for i, paper in enumerate(papers):
                        paper_strings.append(
                            f"{i}: {paper.get('title')}. {', '.join(a.get('name', '') for a in paper.get('authors',[]))}. {paper.get('venue')}, {paper.get('year')}.\n"
                            f"Citações: {paper.get('citationCount')}\nResumo: {paper.get('abstract')}"
                        )
                    papers_str = "\n\n".join(paper_strings)

            except Exception as e:
                print(f"Erro durante a verificação de novidade: {e}")
                break

        idea["novel"] = novel

    with open(os.path.join(base_dir, "ideas.json"), "w", encoding='utf-8') as f:
        json.dump(ideas, f, indent=4, ensure_ascii=False)
    return ideas
