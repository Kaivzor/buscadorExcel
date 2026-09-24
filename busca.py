import pandas as py  # type: ignore[import-untyped]

arquivo = "Provando Comidas.xlsx"

planilha = py.read_excel(arquivo)

print("Colunas Disponíveis:")
for coluna in planilha.columns:
    print(coluna)
coluna_escolhida = input("Digite o nome da coluna que deseja visualizar: ")

termo = input("Digite o termo que deseja encontrar: ")

resultados = planilha[
    planilha[coluna_escolhida].str.contains(termo, case=False, na=False)
    ]
print("\nResultados encontrados:", len(resultados))

resultados.to_excel("resultadosBusca.xlsx", index=False)
print("Resultados salvos em 'resultadosBusca.xlsx'")

contagem_usuarios = (
    planilha 
    .groupby("autor")
    .size()
    .reset_index(name="ContagemComentarios")
)
contagem_usuarios.to_excel("contagemUsuarios.xlsx", index=False)
print("Contagem de comentários por usuário salva em 'contagemUsuarios.xlsx'")

oi pedro
