/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_count_if.c                                      :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/11 19:41:11 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/11 19:52:53 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

void ft_putnbr(int n)
{
    char c;
    
    if (n >= 10)
        ft_putnbr(n / 10);
    c = (n % 10) + '0';
    write(1, &c, 1);
}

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

int ft_count_if(char **tab, int length, int(*f)(char*))
{
    int i;
    int retour;

    i = 0;
    retour = 0;
    while (i < length)
    {
        if (f(tab[i]) == 1)
            retour++;
        i++;
    }
    return (retour);
}

int main (void)
{
    int o;
    char *tab[4] = {"Bon", "Okk", "Sflfal", NULL};
    
    o = ft_count_if(tab, 3, &verifie_tab);
    ft_putnbr(o);
    return 0;
}
