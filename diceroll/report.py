import os
from jinja2 import Environment, FileSystemLoader
from diceroll.statistics import summarize_rolls

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), 'templates')

def render_report(rolls, template_name='report_template.j2'):
    """
    Render a dice roll report as HTML using Jinja2 templates.
    :param rolls: List of roll outcome dictionaries.
    :param template_name: Name of the Jinja2 template to use.
    :return: Rendered HTML report as string.
    """
    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
    template = env.get_template(template_name)
    summary = summarize_rolls(rolls)
    context = {
        'rolls': rolls,
        'summary': summary,
    }
    return template.render(**context)
