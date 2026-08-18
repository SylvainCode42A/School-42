/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_any.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/11 19:17:48 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/11 19:40:02 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <stdio.h>

int verifie_tab(char *str)
{
    int i;

    i = 0;
    while (str[i])
        i++;
    if (i != 3)
        return 0;
    return 1;
}

int ft_any(char **tab, int(*f)(char*))
{
    int i;

    i = 0;
    while (tab[i])
    {
        if (f(tab[i]) == 1)
            return 1;
        i++;
    }
    return (0);
}

int main (void)
{
    char *tab[4] = {"Bon", "Okk", "Sal", NULL};
    int o = ft_any(tab, &verifie_tab);
    printf("%d", o);
    return 0;
}
