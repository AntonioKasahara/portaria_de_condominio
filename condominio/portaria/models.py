from django.db import models
from django.utils import timezone


class Entrada(models.Model):
    TIPO_CHOICES = [
        ("Morador", "Morador"),
        ("Visitante", "Visitante"),
        ("Veículo", "Veículo"),
        ("Prestador", "Prestador"),
    ]

    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default="Visitante")
    nome = models.CharField(max_length=120)
    documento_placa = models.CharField(max_length=40, blank=True, default="-")
    destino = models.CharField(max_length=120)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.tipo} - {self.nome}"

    @property
    def horario(self):
        return timezone.localtime(self.criado_em).strftime("%H:%M")


class Ocorrencia(models.Model):
    CATEGORIA_CHOICES = [
        ("Barulho", "Barulho"),
        ("Segurança", "Segurança"),
        ("Manutenção", "Manutenção"),
        ("Convivência", "Convivência"),
        ("Outro", "Outro"),
    ]
    STATUS_CHOICES = [
        ("Aberta", "Aberta"),
        ("Em andamento", "Em andamento"),
        ("Resolvida", "Resolvida"),
    ]

    categoria = models.CharField(max_length=30, choices=CATEGORIA_CHOICES, default="Outro")
    local_unidade = models.CharField(max_length=120)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Aberta")
    descricao = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.categoria} ({self.status})"

    @property
    def horario(self):
        return timezone.localtime(self.criado_em).strftime("%H:%M")

class Entrega(models.Model):
    TIPO_VOLUME_CHOICES = [
        ("Caixa / Pacote", "Caixa / Pacote"),
        ("Envelope / Carta", "Envelope / Carta"),
        ("Delivery / Mercado", "Delivery / Mercado"),
        ("Outro", "Outro"),
    ]
    STATUS_CHOICES = [
        ("Aguardando retirada", "Aguardando retirada"),
        ("Entregue", "Entregue"),
    ]

    morador = models.ForeignKey(
        "Morador",
        on_delete=models.PROTECT,
        related_name="entregas",
        null=True,
        blank=True,
    )
    destinatario = models.CharField(max_length=120, blank=True)
    unidade = models.CharField(max_length=120, blank=True)
    tipo_volume = models.CharField(
        max_length=40,
        choices=TIPO_VOLUME_CHOICES,
        default="Caixa / Pacote",
    )
    transportadora = models.CharField(max_length=80, blank=True, default="")
    codigo_rastreio = models.CharField(max_length=80, blank=True, default="-")
    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default="Aguardando retirada",
    )
    retirada = models.BooleanField(default=False)
    data_recebimento = models.DateTimeField(auto_now_add=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.destinatario} - {self.unidade}"

    @property
    def horario(self):
        return timezone.localtime(self.criado_em).strftime("%H:%M")


class Morador(models.Model):
    VINCULO_CHOICES = [
        ("Proprietário", "Proprietário"),
        ("Inquilino", "Inquilino"),
        ("Dependente", "Dependente"),
    ]

    nome = models.CharField(max_length=120)
    documento = models.CharField(max_length=40)
    unidade = models.CharField(max_length=120)
    telefone = models.CharField(max_length=30)
    tipo_morador = models.CharField(max_length=20, choices=VINCULO_CHOICES, default="Proprietário")
    placa_veiculo = models.CharField(max_length=20, blank=True, default="-")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.nome} ({self.unidade})"


class Funcionario(models.Model):
    CARGO_CHOICES = [
        ("Porteiro", "Porteiro"),
        ("Zelador", "Zelador"),
        ("Serviços gerais / Limpeza", "Serviços gerais / Limpeza"),
        ("Manutenção", "Manutenção"),
        ("Administração", "Administração"),
    ]
    TURNO_CHOICES = [
        ("Manhã", "Manhã"),
        ("Tarde", "Tarde"),
        ("Noite", "Noite"),
        ("12x36", "12x36"),
    ]
    STATUS_CHOICES = [
        ("Ativo", "Ativo"),
        ("Férias", "Férias"),
        ("Afastado", "Afastado"),
    ]

    nome = models.CharField(max_length=120)
    documento = models.CharField(max_length=40)
    cargo = models.CharField(max_length=40, choices=CARGO_CHOICES, default="Porteiro")
    turno = models.CharField(max_length=20, choices=TURNO_CHOICES, default="Manhã")
    telefone = models.CharField(max_length=30)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Ativo")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.nome} - {self.cargo}"
