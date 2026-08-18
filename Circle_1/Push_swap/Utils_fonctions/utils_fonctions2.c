#include "ft_push_swap.h"

int ft_strlen(char const *s)
{
    int i;

    i = 0;
    while(s[i])
        i++;
    return (i);
}

int	count_words(char const *s, char c)
{
	int	count;
	int	in_word;
	int	i;

	count = 0;
	i = 0;
	in_word = 0;
	while (s[i])
	{
		if (s[i] != c && in_word == 0)
		{
			in_word = 1;
			count++;
		}
		else if (s[i] == c)
			in_word = 0;
		i++;
	}
	return (count);
}

char	**ft_split(char const *s, char c)
{
    char    **tab;
    int     i;
    int     start;
    int     j;

    tab = malloc(sizeof(char *) * (count_words(s, c) + 1));
    if (!tab)
        return (NULL);
    i = 0;
    j = 0;
    while (s[i])
    {
        while (s[i] == c)
            i++;
        if (!s[i])
            break;
        start = i;
        while (s[i] && s[i] != c)
            i++;
        tab[j++] = ft_substr(s, start, i - start);
    }
    tab[j] = NULL;
    return (tab);
}

char	*ft_substr(char const *s, unsigned int start, size_t len)
{
    size_t i;
    size_t total;
    char *sub;
    size_t s1_len;
    
    if (!s)
        return NULL;
    s1_len = ft_strlen(s);
    if (start >= s1_len)
        return malloc(1);
    if (s1_len - start < len)
        total = s1_len - start;
    else 
        total = len;
    sub = malloc((sizeof(char) * total) + 1);
    if (!sub)
        return NULL;
    i = 0;
    while (i < total)
    {
        sub[i] = s[start + i];
        i++;
    }
    sub[i] = '\0';
    return (sub);
}
