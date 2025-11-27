from ...registry import register_command


@register_command('text', 'reverse')
def reverse_text(text: str):
    reversed_text = text[::-1]
    print(f'reversed: {reversed_text}')