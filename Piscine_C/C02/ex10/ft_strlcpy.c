/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ex10.c                                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/02 10:43:51 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/02 11:06:29 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <stdio.h>

int ft_strlen(char *src)
{
    int i;
    
    i = 0;
    while (src[i])
        i++;
    return i;
}

unsigned int ft_strlcpy(char *dest, char *src, unsigned int size)
{
    int count;
    int i;

    i = 0;
    count = ft_strlen(src);
    while (src[i] && i < size - 1)
    {
        dest[i] = src[i];
        i++;
    }
    dest[i] = '\0';
    return count;
}

int main (void)
{
    char dest[50];

    int o = ft_strlcpy(dest, "Bonjour", 50);
    printf("%d\n", o);
    printf("%s", dest);
    return 0;
}
