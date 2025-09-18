"""
Módulo de Geração de Ideias Decoloniais para IA
Focado na criação de ideias de pesquisa que respeitam saberes ancestrais
"""

import os
import json
from ai_scientist_decolonial import get_response_from_llm, extract_json_between_markers

# Prompts com perspectiva decolonial
idea_first_prompt = """{task_description}
<experiment.py>
{code}
</experiment.py>

Aqui estão as ideias que você já gerou:
'''
{prev_ideas_string}
'''
Crie a próxima ideia impactante e criativa para pesquisa experimentais com direções e orientações objetivas e claras para serem investigadas com o código fornecido.
Observe que você não terá acesso a recursos ou conjuntos de dados adicionais.
Certifique-se de que qualquer ideia não seja superajustada ao conjunto de dados de treinamento ou modelo específico e tenha um significado mais amplo.

Como pesquisador do Sul Global, considere:
- Como esta pesquisa pode fortalecer comunidades marginalizadas?
- De que forma podemos evitar reproduzir vieses coloniais?
- Como incluir saberes ancestrais e práticas comunitárias?
- Qual o impacto social e cultural desta tecnologia?

Responda no seguinte formato:

THOUGHT:
<THOUGHT>

NEW IDEA JSON:
```json
<JSON>
```
Em <THOUGHT>, discuta brevemente suas intuições e motivações para a ideia. Detalhe seu plano de alto nível, escolhas de design necessárias e resultados ideais dos experimentos. Justifique como a ideia é diferente das existentes e como ela contribui para a decolonização da IA.

Em <JSON>, forneça a nova ideia no formato JSON com os seguintes campos:
- "Name": Um descritor abreviado da ideia. Minúsculas, sem espaços, underscores permitidos.
- "Title": Um título para a ideia, será usado para a redação do relatório.
- "Experiment": Um esboço da implementação. Ex: quais funções precisam ser adicionadas ou modificadas, como os resultados serão obtidos, ...
- "Interestingness": Uma classificação de 1 a 10 (do menor para o maior).
- "Feasibility": Uma classificação de 1 a 10 (do menor para o maior).
- "Novelty": Uma classificação de 1 a 10 (do menor para o maior).
- "Decolonial_Impact": Uma classificação de 1 a 10 sobre o potencial de impacto decolonial.

Seja cauteloso e realista em suas avaliações.
Este JSON será analisado automaticamente, portanto, garanta que o formato seja preciso.
Você terá {num_reflections} rodadas para iterar sobre a ideia, mas não precisa usar todas.
"""

idea_reflection_prompt = """Rodada {current_round}/{num_reflections}.
Em seus pensamentos, primeiro considere cuidadosamente a qualidade, novidade e viabilidade da ideia que você acabou de criar.
Inclua quaisquer outros fatores que você acha importantes na avaliação da ideia, especialmente:
- Potencial de impacto decolonial
- Respeito aos saberes ancestrais
- Benefício para comunidades marginalizadas
- Sustentabilidade e ética

Garanta que a ideia seja clara e concisa, e que o JSON esteja no formato correto.
Não complique demais as coisas.
Na próxima tentativa, tente refinar e melhorar sua ideia.
Mantenha o espírito da ideia original, a menos que haja problemas gritantes.

Responda no mesmo formato de antes:
THOUGHT:
<THOUGHT>

NEW IDEA JSON:
```json
<JSON>
```

Se não houver nada para melhorar, simplesmente repita o JSON anterior EXATAMENTE após o pensamento e inclua "Estou pronto" no final dos pensamentos, mas antes do JSON.
SOMENTE INCLUA "Estou pronto" SE VOCÊ NÃO ESTIVER FAZENDO MAIS ALTERAÇÕES.
"""

def generate_ideas(
        base_dir,
        client,
        model,
        skip_generation=False,
        max_num_generations=20,
        num_reflections=5,
):
    """
    Gera ideias de pesquisa com perspectiva decolonial
    
    Args:
        base_dir: Diretório base com os arquivos de configuração
        client: Cliente da API do modelo de linguagem
        model: Nome do modelo a ser usado
        skip_generation: Se True, carrega ideias existentes
        max_num_generations: Número máximo de ideias a gerar
        num_reflections: Número de iterações de refinamento por ideia
    
    Returns:
        Lista de ideias geradas
    """
    ideas_file = os.path.join(base_dir, "ideas.json")

    if skip_generation:
        try:
            with open(ideas_file, "r", encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            print("Nenhum arquivo de ideias existente ou válido encontrado. Gerando novas ideias.")

    idea_str_archive = []
    with open(os.path.join(base_dir, "seed_ideas.json"), "r", encoding='utf-8') as f:
        seed_ideas = json.load(f)
    idea_str_archive.extend([json.dumps(idea, ensure_ascii=False) for idea in seed_ideas])

    with open(os.path.join(base_dir, "experiment.py"), "r", encoding='utf-8') as f:
        code = f.read()
    with open(os.path.join(base_dir, "prompt.json"), "r", encoding='utf-8') as f:
        prompt = json.load(f)

    for i in range(max_num_generations):
        print(f"\nGerando ideia {i + 1}/{max_num_generations}")
        try:
            prev_ideas_string = "\n\n".join(idea_str_archive)
            msg_history = []
            text, msg_history = get_response_from_llm(
                idea_first_prompt.format(
                    task_description=prompt["task_description"],
                    code=code,
                    prev_ideas_string=prev_ideas_string,
                    num_reflections=num_reflections,
                ),
                client=client, model=model, system_message=prompt["system"],
            )
            json_output = extract_json_between_markers(text)

            for j in range(num_reflections - 1):
                if "Estou pronto" in text:
                    print(f"Geração de ideia convergiu após {j + 1} iterações.")
                    break
                print(f"Reflexão {j + 2}/{num_reflections}")
                text, msg_history = get_response_from_llm(
                    idea_reflection_prompt.format(current_round=j + 2, num_reflections=num_reflections),
                    client=client, model=model, system_message=prompt["system"], msg_history=msg_history,
                )
                latest_json = extract_json_between_markers(text)
                if latest_json:
                    json_output = latest_json

            if json_output:
                idea_str_archive.append(json.dumps(json_output, ensure_ascii=False))
        except Exception as e:
            print(f"Falha ao gerar ideia: {e}")

    ideas = [json.loads(s) for s in idea_str_archive]
    with open(ideas_file, "w", encoding='utf-8') as f:
        json.dump(ideas, f, indent=4, ensure_ascii=False)
    return ideas
