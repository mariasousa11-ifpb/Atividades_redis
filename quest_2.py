import fakeredis

# Conecta ao Redis em memória
r = fakeredis.FakeRedis(decode_responses=True)

chave_ranking = "ranking:jogadores"
r.delete(chave_ranking)

# 1. Adicionar pontuações iniciais (ZADD)
# O dicionário mapeia {nome_do_jogador: pontuacao}
jogadores = {
    "Ana": 1200,
    "Bruno": 850,
    "Carla": 1950,
    "Diego": 1500,
    "Elena": 2100,
    "Fabio": 980,
    "Gabi": 1750,
}
r.zadd(chave_ranking, jogadores)

# 2. Atualizar pontuações
# Forma A: Definir uma nova pontuação exata (ZADD sobrescreve o valor)
r.zadd(chave_ranking, {"Bruno": 1800})

# Forma B: Somar pontos à pontuação atual (ZINCRBY)
r.zincrby(chave_ranking, 400, "Diego")  # Diego vai de 1500 para 1900

# 3. Listar o Top 5 jogadores (ZREVRANGE ordena do maior para o menor score)
# Índices 0 a 4 pegam os 5 primeiros; withscores=True traz o nome e a pontuação
top_5 = r.zrevrange(chave_ranking, 0, 4, withscores=True)

print("=== TOP 5 JOGADORES ===")
for posicao, (jogador, pontos) in enumerate(top_5, start=1):
    print(f"{posicao}º lugar: {jogador} - {int(pontos)} pts")