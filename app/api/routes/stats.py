from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..core.database_config import get_db
from ..models.transaction_model import Transaction
from ..models.audit_model import Audit
from ..api.routes.auth import get_current_user

router = APIRouter()


@router.get("/stats")
async def get_dashboard_stats(db: Session = Depends(get_db), current_user: dict = Depends(get_current_user)):
    """Estatísticas para o dashboard"""

    # Total de transações
    total_transactions = db.query(func.count(Transaction.id)).scalar()

    # Receita total
    total_revenue = db.query(func.sum(Transaction.revenue)).scalar() or 0

    # Transações por período (últimos 12 meses)
    period_stats = db.query(
        Transaction.period,
        func.count(Transaction.id).label('count'),
        func.sum(Transaction.revenue).label('revenue')
    ).group_by(Transaction.period).order_by(Transaction.period.desc()).limit(12).all()

    # Status de auditoria
    audit_count = db.query(func.count(Audit.id)).scalar()

    # Últimas operações
    recent_audits = db.query(Audit).order_by(Audit.created_at.desc()).limit(5).all()

    return {
        "total_transactions": total_transactions,
        "total_revenue": float(total_revenue),
        "period_stats": [
            {
                "period": stat.period,
                "count": stat.count,
                "revenue": float(stat.revenue or 0)
            } for stat in period_stats
        ],
        "audit_count": audit_count,
        "recent_audits": [
            {
                "operation": audit.operation,
                "level": audit.level,
                "created_at": audit.created_at.isoformat()
            } for audit in recent_audits
        ]
    }