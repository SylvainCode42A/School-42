/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_map.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/11 19:03:14 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/11 19:16:37 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>
#include <stdlib.h>

void ft_putnbr(int n)
{
    char c;
    
    if (n >= 10)
        ft_putnbr(n / 10);
    c = (n % 10) + '0';
    write(1, &c, 1);
}

int square(int n) {
    return n * n;
}

int *ft_map(int *tab, int length, int(*f)(int))
{
    int i;
    int *p;

    i = 0;
    p = malloc(sizeof(int) * length);
    while (i < length)
    {
        p[i] = f(tab[i]);
        i++;        
    }
    return p;
}

int main (void)
{
    int tab[5] = {7, 9, 4, 3, 8};
    int *p;
    int i;
    
    i = 0;
    p = ft_map(tab, 5, &square);
    while (i < 5)
    {
        ft_putnbr(p[i]);
        if (i < 4)
            write(1, ", ", 2);
        i++;
    }
    free(p);
    return 0;
}
