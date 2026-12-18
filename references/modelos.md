# Caderno e modelos de entrega

Escolha somente o documento necessário. Colchetes indicam campos de trabalho. Na cópia limpa omita campos vazios e mantenha lacunas no caderno.

## Retomada entre conversas

    Projeto / versão / data / formato / duração pretendida
    Documento de destino e última revisão conferida
    Ordem de cenas / próximo ID livre
    ID de bloco | cena | origem | categoria | literal | aprovado para leitura?
    Fatos por personagem | quando tomou conhecimento | fonte
    Continuidade de espaço, tempo, objetos e figurino
    Decisões | versões substituídas | hipóteses descartadas
    Fragmentos fora de ordem | pendências | próxima pergunta

Use versões sucessivas. Para desfazer, restaure o conteúdo escolhido como nova versão. Não confunda ordem dos blocos com ordem em que foram enviados.

## Documentos de desenvolvimento

- Logline de trabalho. [protagonista] [objetivo] [resistência] [risco]. Permita lacunas. Para sinopse, agrupe trechos fornecidos em ordem narrativa. Para argumento, ordene os parágrafos de ação do autor por sequência.
- Escaleta. ID | lugar e tempo | quem está | estado inicial | ação | mudança | ligação com a próxima cena | fonte.
- Bíblia de série. Premissa | regras do mundo | motor recorrente | personagens e relações | limites de tom | arcos | episódios | continuidade.
- Cartão de episódio. Número | abertura | pergunta A | pergunta B | cruzamentos | resolução local | fio pendente.
- Sketch. Normalidade | primeira quebra | regra percebida | variações e custo | reação | saída | tempo medido.
- Mapa técnico. Cena e plano | tamanho e movimento | ação | som | duração | raccord | recursos.
- Roteiro de duas colunas. Uma linha por intervalo. Use para vídeo, publicidade e conteúdo social.

|Tempo + imagem, ação e texto na tela|Voz, ruído, música e silêncio|
|---|---|
| | |

## Texto teatral

    ATO [n] — CENA [n]
    [rubrica aprovada em itálico]
    [PERSONAGEM]
    [fala literal]

Em leitura de mesa, dê espaço para notas. Num roteiro de operação, associe cada deixa de luz ou som ao trecho exato e identifique o operador.

## Audiovisual

    INT. [LOCAL] - DIA

    [ação observável]

                        [PERSONAGEM]
                    [fala]

Escolha INT./EXT. e período somente se informados. Diferencie voz fora do quadro de narração sobre imagem. Use Courier 12 como ponto de partida para leitura. Siga o edital quando houver. Em Fountain, separe ações por linha vazia, mantenha personagem imediatamente antes do diálogo e confira a prévia para evitar interpretar maiúsculas como personagem. Não force numeração de produção.

## Arquivo local

Com Python 3 e python-docx instalado, execute na raiz da skill

    python scripts/exportar.py exemplo.json leitura.docx

Gere JSON conforme exemplo.json. Use tipos titulo, cena, acao, rubrica, personagem, fala ou nota. Mantenha a ordem no array blocos. Só marque aprovado como true para material liberado. Guarde o JSON privado. O exportador gera cópia nova para leitura, sem substituir arquivos. Para importar no Google Docs, envie o DOCX ao Drive, abra com Documentos Google e confira quebras e recuos.
