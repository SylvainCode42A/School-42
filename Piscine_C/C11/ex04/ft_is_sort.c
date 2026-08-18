/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_is_sort.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/11 19:56:01 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/12 16:25:30 by sylvain          ###   ########.fr       */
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

int ft_cmp(int a, int b)
{
    return a - b;
}

int ft_is_sort(int *tab, int length, int(*f)(int, int))
{
    int i;
    int j;
    int o;

    i = 0;
    j = 1;
    while (i < length - 1)
    {
        j = i + 1;
        while (j < length)
        {
            o = 0;
            o = (f(tab[i], tab[j]));
            if (o < 0)
            {
                j++;
                continue;
            }
            else
                return 0;            
            j++;
        }
        i++;
    }
    return 1;
}

int main (void)
{
    int tab[5] = {1, 2, 3, 4, 5};
    
    ft_putnbr(ft_is_sort(tab, 5, &ft_cmp));
    write (1, "\n", 1);
    return 0;
}
