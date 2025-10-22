from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.database import engine, get_db, Base
from app.models import UsuarioBoliviano, DatosEconomicosBolivia

# Crear tablas en la base de datos
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Bolivian Wealth Guard API",
    description="API para protección financiera de bolivianos",
    version="1.0.0"
)

# Configurar CORS para permitir frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "¡Bolivian Wealth Guard API está funcionando!"}

@app.get("/api/salud")
def salud():
    return {"estado": "ok", "proyecto": "Bolivian Wealth Guard", "pais": "Bolivia"}

@app.get("/api/devaluacion/{monto_bs}")
def calcular_devaluacion(monto_bs: float):
    """Calcula cuánto pierdes por devaluación del Boliviano"""
    # Datos para Bolivia
    tasa_devaluacion_anual = 0.05  # 5% anual
    tipo_cambio_actual = 6.96  # BS por USD
    
    perdida_anual = monto_bs * tasa_devaluacion_anual
    equivalente_usdt = monto_bs / tipo_cambio_actual
    
    return {
        "monto_original_bs": monto_bs,
        "perdida_anual_bs": round(perdida_anual, 2),
        "perdida_porcentaje": round(tasa_devaluacion_anual * 100, 2),
        "equivalente_usdt": round(equivalente_usdt, 2),
        "tipo_cambio_actual": tipo_cambio_actual,
        "mensaje": f"Si guardas {monto_bs} BS, pierdes {round(perdida_anual, 2)} BS anuales por devaluación"
    }

@app.get("/api/usuarios")
def listar_usuarios(db: Session = Depends(get_db)):
    """Lista todos los usuarios (para probar la base de datos)"""
    usuarios = db.query(UsuarioBoliviano).all()
    return {"total_usuarios": len(usuarios), "usuarios": usuarios}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)