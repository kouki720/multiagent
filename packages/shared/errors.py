class AppError(Exception):
    """Erreur de base de l'application."""


class NotFoundError(AppError):
    """Ressource introuvable."""


class ValidationError(AppError):
    """Données invalides."""


class ApprovalRequiredError(AppError):
    """Action nécessitant une approbation humaine."""


class BudgetExceededError(AppError):
    """Budget de tokens ou de temps dépassé."""
