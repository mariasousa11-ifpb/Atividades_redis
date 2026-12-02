import fakeredis

# Usa o FakeRedis em vez de tentar conectar na porta 6379
r = fakeredis.FakeRedis(decode_responses=True)

chave = "tarefas:usuario_1"
r.delete(chave)

# 1. Adicionar tarefas
r.rpush(chave, "Estudar Python", "Praticar Redis", "Subir código no GitHub")

# 2. Listar tarefas
tarefas = r.lrange(chave, 0, -1)
print("Tarefas adicionadas:", tarefas)

# 3. Remover tarefa
r.lrem(chave, 1, "Praticar Redis")

# 4. Listar novamente
tarefas_atualizadas = r.lrange(chave, 0, -1)
print("Tarefas após remoção:", tarefas_atualizadas)