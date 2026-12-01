"""Excepciones de dominio del backend."""


class UsuarioAlreadyExistsError(Exception):
    """El correo electr├│nico ya est├í registrado."""

    def __init__(self, email: str) -> None:
        self.email = email
        super().__init__(
            f"El correo electr├│nico '{email}' ya est├í registrado."
        )


class CredencialesInvalidasError(Exception):
    """El correo o la contrase├▒a no son v├ílidos."""

    def __init__(
        self,
        mensaje: str = "Correo o contrase├▒a incorrectos.",
    ) -> None:
        super().__init__(mensaje)


class TokenInvalidoError(Exception):
    """El token de acceso est├í ausente, es inv├ílido o expir├│."""

    def __init__(
        self,
        mensaje: str = "Token no v├ílido o expirado.",
    ) -> None:
        super().__init__(mensaje)


class ResourceNotFoundError(Exception):
    """No existe un recurso educativo con el identificador solicitado."""

    def __init__(self, resource_id: int) -> None:
        self.resource_id = resource_id
        super().__init__(
            f"Recurso con ID {resource_id} no encontrado."
        )
