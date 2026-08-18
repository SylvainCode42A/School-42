/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_hexdump.c                                       :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/11 17:43:51 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/11 18:43:55 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>
#include <fcntl.h>
#include <errno.h>
#include <libgen.h>
#include <string.h>
#include <stdlib.h>

void print_str(void *addr, unsigned int size)
{
    char  *str;
    unsigned int i;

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
    unsigned int i;
    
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

void *ft_print_memory(void *addr, unsigned int size, unsigned int start_addr)
{
    unsigned int i;
    
    i = 0;
    while (i < size)
    {
        print_hexa_addr(start_addr + i);
        print_hexa_str(addr + i, size - i);
        print_str(addr + i, size - i);
        i += 16;  
    }
    return 0;
}

void print_error(char *file)
{
    char *name;
    char *msg;
    int i;

    i = 0;
    name = basename(file);
    msg = strerror(errno);
    write (2, "ft_hexdump: ", 12);
    while (name[i])
    {
        write (2, &name[i], 1);
        i++;
    }
    write (2, ": ", 2);
    i = 0;
    while (msg[i])
        write (2, &msg[i++], 1);
    write (2, "\n", 1);
}

int ft_strcmp(char *s1, char *s2)
{
    int i;

    i = 0;
    while (s1[i] && s2[i])
    {
        if (s1[i] != s2[i])
            return s1[i] - s2[i];
        i++;
    }
    return s1[i] - s2[i];
}

int main(int argc, char **argv)
{
    int fd;
    int ret;
    int i;
    char buffer[3000];
    unsigned long addr;
    
    i = 2; 
    addr = 0;   
    if (argc < 3)
    {
        write(2, "File missing.\n", 14);
        return 1;    
    }
    if (ft_strcmp(argv[1], "-C") != 0)
    {
        write(2, "Option -C missing.\n", 20);
        return (1);
    }

    while (i < argc)
    {
        fd = open(argv[i], O_RDONLY);
        if (fd == -1)
        {
            print_error(argv[i]);
            i++;
            continue;
        }
        while ((ret = read(fd, buffer, 3000)) > 0)
        {
            ft_print_memory(buffer, ret, addr);
            addr += ret;
        }
        close(fd);
        i++;
    }
    return 0;
}
