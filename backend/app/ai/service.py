"""
AI Service

Orchestrates AI content generation for scenarios and defense strategies.
"""

import json
from typing import Dict

from app.ai.llm_client import llm_client
from app.ai.prompts import get_attack_scenario_prompt, get_defense_strategy_prompt


async def generate_attack_scenario(scenario_config) -> Dict:
    """
    Generate an AI attack scenario based on configuration.
    
    Args:
        scenario_config: Scenario configuration object
    
    Returns:
        Dictionary containing AI-generated scenario content
    """
    config_dict = {
        "attackType": scenario_config.attackType,
        "networkSize": scenario_config.networkSize,
        "targetSystem": scenario_config.targetSystem,
        "difficulty": scenario_config.difficulty,
        "mode": scenario_config.mode
    }
    
    prompt = get_attack_scenario_prompt(config_dict)
    
    try:
        response = await llm_client.generate_text(prompt)
        
        # Try to parse JSON response
        try:
            scenario_data = json.loads(response)
        except json.JSONDecodeError:
            # Fallback to mock data if parsing fails
            scenario_data = _generate_fallback_scenario(config_dict)
        
        return scenario_data
    
    except Exception as e:
        print(f"Error generating AI scenario: {str(e)}")
        return _generate_fallback_scenario(config_dict)


async def generate_defense_strategy(simulation_data: Dict) -> Dict:
    """
    Generate AI defense strategy recommendations.
    
    Args:
        simulation_data: Simulation results
    
    Returns:
        Dictionary containing defense recommendations
    """
    prompt = get_defense_strategy_prompt(simulation_data)
    
    try:
        response = await llm_client.generate_text(prompt)
        
        # Try to parse JSON response
        try:
            defense_data = json.loads(response)
        except json.JSONDecodeError:
            defense_data = _generate_fallback_defense()
        
        return defense_data
    
    except Exception as e:
        print(f"Error generating defense strategy: {str(e)}")
        return _generate_fallback_defense()


def _generate_fallback_scenario(config: Dict) -> Dict:
    """Generate fallback scenario if AI fails."""
    attack_type = config["attackType"]
    
    return {
        "story": f"This is a simulated {attack_type} attack scenario for educational purposes. "
                 f"The attack targets a {config['targetSystem']} environment with {config['networkSize']} network size. "
                 f"This scenario is designed for {config['difficulty']} level training.",
        "entryPoint": "Simulated external network connection",
        "timelineSummary": "Attack progresses through reconnaissance, exploitation, and data access phases",
        "vulnerabilitiesExploited": [
            "Unpatched software vulnerability",
            "Weak authentication mechanism",
            "Insufficient access controls"
        ],
        "simulatedToolsUsed": [
            "NetworkScanner-Sim",
            "ExploitFramework-Edu",
            "DataExtractor-Mock"
        ],
        "targetedAssets": [
            "User workstations",
            "Application servers",
            "Database systems"
        ]
    }


def _generate_fallback_defense() -> Dict:
    """Generate fallback defense strategy if AI fails."""
    return {
        "firewallRules": [
            "Block unauthorized outbound connections",
            "Restrict access to sensitive ports",
            "Enable stateful packet inspection"
        ],
        "idsAlerts": [
            "Detect unusual network scanning patterns",
            "Alert on privilege escalation attempts",
            "Monitor for data ex filtration attempts"
        ],
        "patchActions": [
            "Apply latest security updates",
            "Update vulnerable software components",
            "Implement security configuration baselines"
        ],
        "socResponseSteps": [
            "Isolate affected systems",
            "Preserve forensic evidence",
            "Analyze attack patterns",
            "Update threat intelligence",
            "Implement blocking rules"
        ]
    }
