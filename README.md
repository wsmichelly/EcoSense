# EcoSense

Estação ambiental inteligente em evolução modular, desenvolvida como projeto prático de estudos. O sistema começa de forma totalmente simulada (sem sensor físico no início) e evolui gradualmente até integrar conceitos de hardware e inteligência artificial.

## Módulos do Projeto (PNAAT)

- **Módulo 1:** Fundamentos em Python
- **Módulo 2:** Fundamentos em Eletricidade
- **Módulo 3:** Introdução a Sistemas Embarcados
- **Módulo 4:** Fundamentos de IA em Sistemas Embarcados

## Estado Atual

- **Módulo 1 (em andamento):**
  - `modulo-01-python/buffer_leituras.py`: funções reutilizáveis em Python puro utilizando `list` nativa para simular uma janela deslizante de leituras de temperatura (°C).
  - `modulo-01-python/main.py`: script de teste para validar o registro e o resumo das leituras.

## Como Executar

A partir da raiz da pasta `EcoSense`, execute no terminal:

```powershell
python modulo-01-python/main.py
```

## Decisão Técnica

Neste início, foi utilizado list nativa com pop(0) para controlar o limite da janela de leituras. Essa escolha mantém o código transparente, facilita o debug e consolida a base de manipulação de listas antes de avançar para abstrações mais complexas (como deque).

## Roadmap (Planejado)

   - [x] Estrutura inicial de pastas e versionamento no Git/GitHub

   - [x] Buffer básico de temperaturas simuladas em list pura

   - [ ] Testes e tratamento de casos de borda no Módulo 1 (lista vazia, índice inválido)

   - [ ] Integração com conceitos de eletricidade (Módulo 2)

   - [ ] Simulação de hardware e sensores (Módulo 3)

   - [ ] Comparação entre regras simples e modelo de IA embarcada (Módulo 4)