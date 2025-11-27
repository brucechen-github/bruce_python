from ...registry import register_command


@register_command('text', 'count')
def count_words(text: str):
    word_count = len(text.split())
    print(f'word count: {word_count}')