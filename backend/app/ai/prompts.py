"""
AI Prompts

Safe, constrained prompts for generating attack narratives and defense strategies.
"""


def get_attack_scenario_prompt(scenario_config: dict) -> str:
    """
    Generate prompt for creating an attack scenario narrative.
    
    Args:
        scenario_config: Scenario configuration
    
    Returns:
        Formatted prompt string
    """
    prompt = f"""
You are an educational cybersecurity training assistant. Generate a SIMULATED attack scenario for training purposes.

THIS IS FOR EDUCATION ONLY. DO NOT GENERATE REAL ATTACK CODE OR EXPLOITS.

Scenario Configuration:
- Attack Type: {scenario_config['attackType']}
- Network Size: {scenario_config['networkSize']}
- Target System: {scenario_config['targetSystem']}
- Difficulty: {scenario_config['difficulty']}
- Mode: {scenario_config['mode']}

Please generate a detailed but PURELY DESCRIPTIVE scenario including:
1. A compelling story/narrative (2-3 paragraphs)
2. Entry point description
3. High-level timeline summary
4. Conceptual vulnerabilities exploited (described, not executable)
5. Simulated tool names (abstracted, no real tools)
6. Targeted assets description

IMPORTANT: Generate only educational descriptions. No executable code, no real exploit techniques, no actual attack commands.

Format your response as JSON with keys: story, entryPoint, timelineSummary, vulnerabilitiesExploited (array), simulatedToolsUsed (array), targetedAssets (array).
"""
    return prompt


def get_defense_strategy_prompt(simulation_data: dict) -> str:
    """
    Generate prompt for creating defense recommendations.
    
    Args:
        simulation_data: Simulation results data
    
    Returns:
        Formatted prompt string
    """
    prompt = f"""
You are an educational cybersecurity training assistant. Generate EDUCATIONAL defense strategy recommendations.

Attack Type: {simulation_data.get('attackType', 'Unknown')}
Compromised Systems: {len(simulation_data.get('compromisedNodes', []))}

Please generate educational defense recommendations including:
1. Firewall rule concepts (descriptive, vendor-agnostic, 3-5 rules)
2. IDS/IPS alert ideas (conceptual, 3-5 alerts)
3. Patch management actions (general guidance, 3-5 actions)
4. SOC response steps (runbook-style, 5-7 steps)

IMPORTANT: Provide educational guidance only. No vendor-specific commands, no production configurations.

Format your response as JSON with keys: firewallRules (array), idsAlerts (array), patchActions (array), socResponseSteps (array).
"""
    return prompt
