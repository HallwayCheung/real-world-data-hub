from fastapi import APIRouter, Query
from typing import Optional, List

from app.services.multi_source_generator import MultiSourceGenerator
from app.services.scenario_service import ScenarioService
from app.services.cache_service import cache

router = APIRouter(prefix="/scenarios", tags=["scenarios"])

generator = MultiSourceGenerator()
scenario_service = ScenarioService()


@router.get("")
async def list_scenarios():
    """列出所有可用场景"""
    scenarios = scenario_service.list_scenarios()
    return {
        "status": "success",
        "scenarios": scenarios,
        "total": len(scenarios),
    }


@router.get("/{scenario_id}")
async def analyze_scenario(scenario_id: str, days: int = Query(default=7, ge=1, le=30)):
    """分析特定场景"""
    cache_key = f"scenario:{scenario_id}:{days}"
    cached = cache.get(cache_key)
    if cached:
        return cached

    all_data = generator.generate_all_sources(days)
    result = scenario_service.analyze_scenario(scenario_id, all_data)

    data = {
        "status": "success",
        "scenario": {
            "id": scenario_id,
            "name": result.name,
            "description": result.description,
            "conditions": result.conditions,
            "predictions": result.predictions,
            "impact_analysis": result.impact_analysis,
            "confidence": result.confidence,
        },
    }

    cache.set(cache_key, data, ttl=600)
    return data


@router.post("/compare")
async def compare_scenarios(
    scenario_ids: List[str],
    days: int = Query(default=7, ge=1, le=30),
):
    """对比多个场景"""
    all_data = generator.generate_all_sources(days)
    results = scenario_service.compare_scenarios(scenario_ids, all_data)

    return {
        "status": "success",
        "comparisons": results,
    }
