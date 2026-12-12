# 1.0.0 · Verificação / Checks

## Português

Os dez pacotes foram extraídos separadamente. Conferimos a presença da licença integral, do aviso de autoria e do guia de uso em cada ZIP. Conferimos o conteúdo de cada ZIP contra os arquivos de origem, os caminhos relativos, a presença dos guias nos dois idiomas e os metadados YAML das skills. Os dez identificadores de artigo correspondem a um único download cada. As 26 pastas de skills, incluindo os dois idiomas, contêm o crédito da WeaveCode e uma cópia da SUL-1.0. O resultado de uma skill pode variar conforme o agente e os documentos fornecidos.

- **01 e 04** · Conferência das estruturas e exemplos, sem certificação de comportamento em modelos específicos.
- **02, 08, 09 e 10** · Testes da lógica JavaScript com Node e uma interface de teste simulada. Verificamos cálculos, mudança de idioma, campos inválidos, preparação do texto para exportar e reinício dos cenários. A conferência estática dos dois idiomas cobriu 140 controles, incluindo nomes de botões, rótulos de campos e identificadores. A revisão visual e os controles nativos de cópia, impressão e download em navegadores reais ficam pendentes.
- **03** · Nove testes na linha de base. O novo requisito acusa a falha prevista no limite e a solução de referência passa nos nove testes.
- **05** · Três testes e execução do diagnóstico com três pendências esperadas. Sem acesso a servidores.
- **06** · Sete testes e validação da ordem das duas matrizes de exemplo.
- **07** · Uma falha deliberada entre quatro testes. Após aplicar a correção, quatro testes passam em uma cópia extraída. Os modelos de fluxo foram lidos como YAML. Não houve execução em runners remotos nem deploy.

Para verificar um pacote localmente, compare o SHA-256 do ZIP com a linha correspondente em [SHA256SUMS](../downloads/SHA256SUMS).

## English

We extracted all ten packages separately and checked each for the full licence text, attribution and usage guide. We checked archive contents against the source files, local links, both guides and skill YAML metadata. Each of the ten article slugs maps to one download. All 26 skill directories across the two languages include the WeaveCode credit and an exact copy of SUL-1.0. Skill output varies with the agent and input.

- **01 and 04** · Structural and example checks only. No model-specific certification.
- **02, 08, 09 and 10** · JavaScript logic tested in Node with a simulated interface. Tests covered calculations, language changes, invalid input, export text preparation and resets. Static checks across both languages covered 140 controls, including button names, input labels and identifiers. Visual review and native copy, print and download controls in real browsers remain unverified.
- **03** · Nine baseline passes, the intended threshold failure for the new requirement, then nine passes for the reference implementation.
- **05** · Three tests and three expected outstanding issues in the example. No server access.
- **06** · Seven tests and both sample schedules verified.
- **07** · One deliberate failure in four tests, then four passes after applying the patch to an extracted copy. Workflow examples parsed as YAML. No remote runner or deployment.

To check an individual download, compare the SHA-256 of the ZIP with its entry in [SHA256SUMS](../downloads/SHA256SUMS).
