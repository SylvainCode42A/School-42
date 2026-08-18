/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_putstr_non_printable.c                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/02 11:08:51 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/02 12:05:50 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

void ft_putstr_non_printable(char *str)
{
    int i;
    char hex[2];
    
    i = 0;
    while (str[i])
    {
        if (str[i] >= 32 && str[i] <= 126)
            write (1, &str[i], 1);
        else
        {
            write (1, "\\", 1);
            if (str[i] / 16 < 10)
                hex[0] = str[i] / 16 + '0';
            else
                hex[0] = ((str[i] / 16) - 10) + 'a';
            
            if (str[i] % 16 < 10)
                hex[1] = str[i] % 16 + '0';
            else
                hex[1] = ((str[i] % 16) - 10) + 'a';
            write (1, hex, 2);
        }
        i++;
    }

}

int main (void)
{
    ft_putstr_non_printable("Bonjour\n\t\0");
    return 0;
}
