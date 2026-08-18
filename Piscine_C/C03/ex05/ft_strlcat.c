/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_strlcat.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/02 15:10:06 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/02 16:35:49 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>
#include <stdio.h>

int count_all(char *dest, char *src, unsigned int size)
{
    int len_src;
    int len_dest;

    len_dest = 0;
    len_src = 0;
    while (src[len_src])
        len_src++;
    while (dest[len_dest])
        len_dest++;
    if (size <= len_dest)
        return size + len_src;
    return len_src + len_dest;
}

unsigned int ft_strlcat(char *dest, char *src, unsigned int size)
{
    int i;
    int a;
    int count;

    a = 0;
    i = 0;
    count = count_all(dest, src, size);
    while (i < size - 1 && dest[i])
        i++;
    while (i < size - 1 && src[a])
    {
        dest[i] = src[a];
        i++;
        a++;
    }
    dest[i] = '\0';
    return count; 
}

int main (void)
{
    char dest[7] = "Bonjour";
    char *src = " tout le monde";
    int i = ft_strlcat(dest, src, 4);
    printf ("%d\n", i);
    printf ("%s", dest);
    return 0;
}
