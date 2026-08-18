/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_ten_queens_puzzle.c                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/02 22:46:56 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/04 17:59:18 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <stdio.h>

void print_tab(int *tab)
{
    int i;
    
    i = 0;
    while (i < 10)
    {
        printf("[%d] ", tab[i]);
        i++;
    }
}

int verify_tab(int *tab, int i)
{
    int o;
    int h;

    o = 0;
    if (i == 0)
        return 1;
    while (o < i)
    {
        if (tab[o] == tab[i])
            return 0;
        o++;
    }
    h = 0;
    while (h < i)
    {
        if (tab[i] == tab[h] - (h - i))
            return 0;
        if (tab[i] == tab[h] + (h - i))
            return 0;
        h++;
    }
    return 1;
}

int recurse_tab(int i, int *tab)
{
    int o;

    o = 0;
    if (i == 10)
    {
        print_tab(tab);
        printf("\n");
        return 0;
    }
    while (o < 10)
    {
        tab[i] = o;
        if (verify_tab(tab, i))
            recurse_tab(i + 1, tab);
        o++;
    }
    return 0;
}

int ft_ten_queens_puzzle(void)
{
    int tab[10] = {0, 0, 0, 0, 0, 0, 0, 0, 0, 0};

    recurse_tab(0, tab);
    return 0;
}

int main()
{
    ft_ten_queens_puzzle();
    return 0;
}
