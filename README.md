# Sala de Roteiro

**Você escreve. A oficina pergunta, organiza e mantém a continuidade.**

Uma skill em português para desenvolver peças, filmes, séries, sketches, Reels e TikToks. Pode começar por uma imagem, uma fala solta ou um projeto em andamento.

[Baixar a skill em ZIP](https://raw.githubusercontent.com/feitosalucas174/sala-de-roteiro/main/downloads/sala-de-roteiro.zip) · [Guia unificado](https://raw.githubusercontent.com/feitosalucas174/sala-de-roteiro/main/downloads/guia.md) · [Dossiê em Word](https://raw.githubusercontent.com/feitosalucas174/sala-de-roteiro/main/downloads/dossie.docx)

## Como começar

> Ative a Sala de Roteiro. Estou criando uma peça de um ato e nunca escrevi uma logline. Explique com um exemplo separado e me faça uma pergunta de cada vez. Guarde minhas falas exatamente como eu mandar.

|Ambiente|Como usar|
|---|---|
|ChatGPT|Em um Projeto, adicione guia.md aos arquivos e cole a instrução abaixo nas instruções do projeto. Também funciona como material de consulta de um GPT personalizado.|
|Claude|Se sua conta aceitar upload de Skills, importe o ZIP na área de Skills e ative. Como alternativa, use o guia em um projeto.|
|Gemini|Crie um Gem com a instrução abaixo e adicione o guia como conhecimento quando esse recurso estiver disponível.|
|Agentes com suporte a [Agent Skills](https://agentskills.io/specification)|Extraia a pasta sala-de-roteiro no diretório de skills do agente. No Codex local, use ~/.agents/skills/sala-de-roteiro/SKILL.md.|
|Conversa simples|Anexe o guia ou cole seu conteúdo e envie a instrução abaixo. Para retomar, inclua o último caderno.|

> Use o guia Sala de Roteiro como manual desta conversa. Preserve minha autoria e minhas falas literais. Conduza logline, storyline, sinopse, personagens, estrutura e escaleta antes das cenas. Faça uma pergunta por vez. Separe notas e hipóteses da obra. Ao final, entregue o estado de retomada.

Os recursos dependem da conta. O guia não instala extensões nem concede acesso ao Drive. O ZIP contém código opcional para execução local. Para uso sem código, utilize o dossiê em Word ou abra uma cópia no Google Docs.

## Escrever conversando no Google Docs

> Crie um Google Docs privado para este projeto e vá atualizando a cada mensagem. Guarde minhas falas literalmente. Deixe as sugestões no chat. Quando eu disser “pausa”, pare de gravar.

Você também pode indicar um documento existente pelo link. O [modo contínuo](references/google-docs.md) depende de uma integração com escrita já conectada ao assistente. Não há sincronização em segundo plano.

## Percurso

1. [Da ideia à escaleta](references/desenvolvimento.md) com exemplo de conversa e registro de versões.
2. [Oficina de estruturas](references/oficina.md) para escolher forma, duração e ritmo cômico.
3. [Mise-en-scène](references/cena.md) com teste de palco, câmera e quadro vertical.
4. [Modelos](references/modelos.md) de apresentação, continuidade, leitura e produção.
5. [Estante comentada](references/estante.md) e [laboratório de roteiros e sketches](references/laboratorio.md).

## Word local

Com Python 3 em um ambiente virtual, instale a dependência e teste em uma pasta privada.

    python -m pip install python-docx
    python scripts/testar.py
    python scripts/exportar.py exemplo.json leitura.docx

Copie o exemplo para fora do repositório antes de colocar material inédito. O exportador formata blocos aprovados para leitura teatral ou audiovisual. Não sincroniza com o Google Docs.

## Como colaborar

Abra uma issue com um caso fictício, o comportamento esperado e o resultado. Para referências novas, inclua a fonte e diferencie obra vista, roteiro consultado e indicação bibliográfica. Não envie textos alheios nem rascunhos privados.

Antes de propor alterações, teste se a oficina guarda uma fala sem inventar locutor, aceita uma história sem final, preserva uma pausa, mantém a ordem das etapas, distingue uma mudança de ato de uma mudança de cena e sinaliza revisões após trocar o desfecho.

A licença MIT se aplica ao material original deste projeto. As obras citadas pertencem aos respectivos titulares. Nenhuma cessão do texto escrito por usuários é exigida.
