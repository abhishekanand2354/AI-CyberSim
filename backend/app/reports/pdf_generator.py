"""
PDF Report Generator

Generates PDF reports using ReportLab for simulation results.
"""

import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors

from app.config import settings


def generate_simulation_report(simulation: dict, scenario: dict, user: dict) -> str:
    """
    Generate a PDF report for a simulation.
    
    Args:
        simulation: Simulation document
        scenario: Scenario document
        user: User document
    
    Returns:
        Path to generated PDF file
    """
    # Create reports directory if it doesn't exist
    os.makedirs(settings.REPORTS_OUTPUT_DIR, exist_ok=True)
    
    # Generate filename
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = f"simulation_report_{simulation['_id']}_{timestamp}.pdf"
    filepath = os.path.join(settings.REPORTS_OUTPUT_DIR, filename)
    
    # Create PDF document
    doc = SimpleDocTemplate(filepath, pagesize=letter)
    story = []
    styles = getSampleStyleSheet()
    
    # Title
    title = Paragraph(f"<b>Cyber Attack Simulation Report</b>", styles['Title'])
    story.append(title)
    story.append(Spacer(1, 0.2*inch))
    
    # Metadata
    metadata_text = f"""
    <b>Report Generated:</b> {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}<br/>
    <b>User:</b> {user.get('email', 'N/A')}<br/>
    <b>Scenario:</b> {scenario.get('name', 'N/A')}<br/>
    <b>Attack Type:</b> {scenario.get('attackType', 'N/A').upper()}<br/>
    <b>Difficulty:</b> {scenario.get('difficulty', 'N/A').capitalize()}<br/>
    """
    story.append(Paragraph(metadata_text, styles['Normal']))
    story.append(Spacer(1, 0.3*inch))
    
    # Attack Summary
    story.append(Paragraph("<b>Attack Scenario Summary</b>", styles['Heading2']))
    ai_scenario = scenario.get('aiScenario', {})
    attack_summary = ai_scenario.get('story', 'No summary available')
    story.append(Paragraph(attack_summary, styles['Normal']))
    story.append(Spacer(1, 0.2*inch))
    
    # Timeline
    story.append(Paragraph("<b>Attack Timeline</b>", styles['Heading2']))
    phases = simulation.get('phases', [])
    
    timeline_data = [['Phase', 'Duration (s)', 'Status']]
    for phase in phases:
        duration = phase['endTimeOffset'] - phase['startTimeOffset']
        status = 'Success' if phase.get('success', False) else 'Failed'
        timeline_data.append([
            phase['name'].replace('_', ' ').title(),
            f"{duration:.1f}",
            status
        ])
    
    timeline_table = Table(timeline_data)
    timeline_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(timeline_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Risk Scores
    story.append(Paragraph("<b>Risk Assessment</b>", styles['Heading2']))
    risk_scores = simulation.get('riskScores', {})
    
    risk_data = [['Metric', 'Score']]
    risk_data.append(['Threat Severity', f"{risk_scores.get('threatSeverity', 0)}/10"])
    risk_data.append(['Data Loss Risk', f"{risk_scores.get('dataLossRiskPercent', 0):.1f}%"])
    risk_data.append(['Financial Impact', risk_scores.get('financialImpact', 'N/A').upper()])
    risk_data.append(['Downtime Risk', risk_scores.get('downtimeRisk', 'N/A').upper()])
    risk_data.append(['Reputation Impact', risk_scores.get('reputationImpact', 'N/A').upper()])
    
    risk_table = Table(risk_data)
    risk_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    story.append(risk_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Defense Recommendations
    story.append(Paragraph("<b>Defense Recommendations</b>", styles['Heading2']))
    defense_plan = simulation.get('defensePlan', {})
    
    # Firewall rules
    story.append(Paragraph("<b>Firewall Rules:</b>", styles['Heading3']))
    for rule in defense_plan.get('firewallRules', []):
        story.append(Paragraph(f"• {rule}", styles['Normal']))
    story.append(Spacer(1, 0.1*inch))
    
    # IDS Alerts
    story.append(Paragraph("<b>IDS/IPS Alerts:</b>", styles['Heading3']))
    for alert in defense_plan.get('idsAlerts', []):
        story.append(Paragraph(f"• {alert}", styles['Normal']))
    story.append(Spacer(1, 0.1*inch))
    
    # SOC Response
    story.append(Paragraph("<b>SOC Response Steps:</b>", styles['Heading3']))
    for i, step in enumerate(defense_plan.get('socResponseSteps', []), 1):
        story.append(Paragraph(f"{i}. {step}", styles['Normal']))
    
    # Build PDF
    doc.build(story)
    
    return filepath
