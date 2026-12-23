<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=3200&pause=1000&color=2F81F7&center=true&vCenter=true&width=560&height=45&lines=Oi%2C+eu+sou+o+Edu;Suporte+de+TI+em+sistemas+de+cart%C3%B3rio;Estudante+de+ADS+na+UNIASSELVI;Transformando+chamados+em+solu%C3%A7%C3%B5es" alt="Oi, eu sou o Edu. Suporte de TI em sistemas de cartório e estudante de ADS na UNIASSELVI." />

<a href="mailto:edus12248@gmail.com"><img src="https://img.shields.io/badge/E--mail-edus12248%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="E-mail" /></a>
<a href="https://github.com/soyedo229?tab=followers"><img src="https://img.shields.io/github/followers/soyedo229?style=for-the-badge&logo=github&label=Seguidores&color=24292f" alt="Seguidores no GitHub" /></a>
<a href="README.en.md"><img src="https://img.shields.io/badge/Read%20in-English-2F81F7?style=for-the-badge" alt="Read in English" /></a>

</div>

## Sobre mim

Tenho 19 anos, moro em Mato Grosso e trabalho com **suporte de TI para um sistema de cartório**. No dia a dia isso significa investigar erros, orientar usuários, entender regras de negócio que não aparecem na tela e transformar um "não está funcionando" em um problema que dá para resolver.

Em janeiro de 2026 comecei **Análise e Desenvolvimento de Sistemas na UNIASSELVI**. A ideia é usar o que aprendo atendendo usuário para construir software que dê menos motivo para abrir chamado.

```python
from dataclasses import dataclass, field


@dataclass
class Edu:
    idade: int = 19
    local: str = "Mato Grosso, Brasil"
    trabalho: str = "Suporte de TI · sistema de cartório"
    formacao: str = "ADS · UNIASSELVI (desde jan/2026)"
    idiomas: dict[str, str] = field(
        default_factory=lambda: {"português": "nativo", "inglês": "intermediário, estudando"}
    )

    def objetivo(self) -> str:
        return "Migrar para desenvolvimento sem perder o olhar de quem atende o usuário."
```

## Ferramentas

<p>
  <img src="https://skillicons.dev/icons?i=windows,linux,python,js,html,css,mysql,git,github,vscode&perline=10" alt="Windows, Linux, Python, JavaScript, HTML, CSS, MySQL, Git, GitHub e VS Code" />
</p>

## Números

<p align="center">
  <img src="assets/stats-pt.svg" alt="Estatísticas no GitHub" width="49%" />
  <img src="assets/languages-pt.svg" alt="Linguagens mais usadas" width="49%" />
</p>

## Atividade recente

<!-- ACTIVITY:START -->
- 🌱 Criou a branch `main` em [soyedo229/sabrina](https://github.com/soyedo229/sabrina) <sub>· 22/12/2026</sub>
- 🌍 Tornou público o repositório [soyedo229/soyedo229](https://github.com/soyedo229/soyedo229) <sub>· 07/12/2026</sub>
<!-- ACTIVITY:END -->

## Dica de suporte do dia

<!-- TIP:START -->
> 💡 Pergunte quando o problema começou e se acontece com outros usuários. Isso já elimina metade das hipóteses.
<!-- TIP:END -->

## Contribuições

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/soyedo229/soyedo229/output/github-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/soyedo229/soyedo229/output/github-snake.svg" alt="Cobrinha comendo o gráfico de contribuições" />
</picture>

<details>
<summary><b>Como este perfil se atualiza sozinho</b></summary>
<br />

Este README é mantido por um pequeno projeto em Python, sem dependências externas, que roda todo dia no GitHub Actions:

| Etapa | O que acontece |
| --- | --- |
| Coleta | Busca contribuições, repositórios e linguagens pela API GraphQL e a atividade pública pela API REST |
| Cálculo | Soma estrelas, calcula a sequência atual e a maior sequência de dias com contribuição |
| Cards | Gera os SVGs de [`assets/`](assets) com tema claro e escuro e animação leve |
| README | Reescreve só os trechos entre marcadores `<!-- SEÇÃO:START -->` nos dois idiomas |
| Dica do dia | Escolhe uma dica de [`data/tips.json`](data/tips.json), a mesma em português e inglês |

O código está em [`src/profile_updater`](src/profile_updater), os testes em [`tests`](tests) e os workflows em [`.github/workflows`](.github/workflows).

</details>

<div align="center">
<sub><!-- UPDATED:START -->Atualizado automaticamente em 23/12/2026<!-- UPDATED:END --></sub>
</div>
