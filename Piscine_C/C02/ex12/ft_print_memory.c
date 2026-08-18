/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_print_memory.c                                  :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/02 12:09:49 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/10 11:47:43 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>

void print_str(void *addr, unsigned int size)
{
    char  *str;
    int i;

    i = 0;
    str = (char *)addr;
    while (i < size && i < 16)
    {
         if (str[i] >= 32 && str[i] <= 126)
            write(1, &str[i], 1);
        else
            write(1, ".", 1);
        i++;
    }
    write (1, "\n", 1);
}

void print_hexa_str(void *addr, unsigned int size)
{
    char *str;
    char hex[2];
    int i;
    
    i = 0;
    str = (char *)addr;
    while (i < 16)
    {
        if (i < size)
        {
            hex[0] = str[i] / 16;
            hex[1] = str[i] % 16;
        
            if (hex[0] >= 10)
                hex[0] = (hex[0] - 10) + 'a';
            else
                hex[0] += '0';
            write (1, &hex[0], 1);
            if (hex[1] >= 10)
            hex[1] = (hex[1] - 10) + 'a';
            else
                hex[1] += '0';
            write (1, &hex[1], 1);
        }
        else
            write(1, "  ", 2);
        if (i % 2 == 1)
            write (1, " ", 1);
        i++;
    }
}

void print_hexa_addr(unsigned long p)
{
    int i;
    char reste[16];

    i = 0;
    while (i < 16)
    {
        reste[i] = p % 16;
        if (reste[i] < 10)
            reste[i] += '0';
        else
            reste[i] = (reste[i] - 10) + 'a';
        p = p / 16;
        i++;
    }
    i = 15;
    while (i >= 0)
    {
        write (1, &reste[i], 1);
        i--;
    }
    write (1," : ", 3);
}

void *ft_print_memory(void *addr, unsigned int size)
{
    unsigned long p;
    int i;
    
    i = 0;
    while (i < size)
    {
        print_hexa_addr((unsigned long)(addr + i));
        print_hexa_str(addr + i, size - i);
        print_str(addr + i, size - i);
        i += 16;  
    }
    return 0;
}

int main ()
{
    char *str = "Salam sale putte fkojf ekie,voznvinvo,zoiv,zoir,volfok";
    ft_print_memory((void *)str, 54);
    return 0;
}
