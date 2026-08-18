/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_split.c                                         :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/02 10:44:08 by sylvain           #+#    #+#             */
/*   Updated: 2025/11/10 13:55:00 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>
#include <stdio.h>
#include <stdlib.h>

int is_sep(char c, char *charset)
{
    int i = 0;
    int o = 0;
    while (charset[o])
    {
        if (charset[o] == c)
            return 1;
        o++;
    }
    return 0;
}

int count_words(char *str, char *charset)
{
    int i;
    int count = 0;

    i = 0;
    while (str[i])
    {
        while (str[i] && is_sep(str[i], charset))
            i++;
        if (str[i] == '\0')
            break;
        count++;
        if (str[i] && !is_sep(str[i], charset))
            i++;
    }
    return count;
}

char **ft_split(char *str, char *charset)
{
    int word;
    int i;
    int w;
    int len;
    int j;

    j = 0;
    w = 0;
    i = 0;
    word = count_words(str, charset);
    char **tab = malloc(sizeof(char *) * (word + 1));
    while (w < word)
    {
        while (str[i] && is_sep(str[i], charset))
            i++;
        len = 0;
        while (str[i + len] && !is_sep(str[i + len], charset))
            len++;
        tab[w] = malloc(sizeof(char) * (len + 1));
        j = 0;
        while (j < len)
            tab[w][j++] = str[i++];
        tab[w][j] = '\0';
        w++;
    }
    tab[w] = NULL;
    return tab;
}

int main(void)
{
    int i;
    int w;
    char **tab;

    w = 0;
    tab = ft_split("Bonjour yrie", "h");
    while (tab[w])
    {
        i = 0;
        while (tab[w][i] != '\0')
        {
            printf ("%c", tab[w][i]);
            i++;
        }
        w++;
    }
    return 0;
}
