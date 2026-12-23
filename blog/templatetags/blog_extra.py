from django import template
from django.utils.safestring import mark_safe
register = template.Library()

@register.simple_tag
def row():
    return mark_safe('<div class="row">')


@register.simple_tag
def endrow():
    return mark_safe("</div>")