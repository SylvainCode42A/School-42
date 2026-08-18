/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_tail.c                                          :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/10 23:39:31 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/11 17:18:54 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>
#include <fcntl.h>
#include <errno.h>
#include <libgen.h>
#include <string.h>
#include <stdlib.h>

int ft_atoi(char *str)
{
    int i = 0;
    int sign = 1;
    int result = 0;

    while ((str[i] >= 9 && str[i] <= 13) || str[i] == ' ')
        i++;
    if (str[i] == '-' || str[i] == '+')
    {
        if (str[i] == '-')
            sign = -1;
        i++;
    }
    while (str[i] >= '0' && str[i] <= '9')
    {
        result = result * 10 + (str[i] - '0');
        i++;
    }
    return result * sign;
}

void print_error(char *file)
{
    char *name;
    char *msg;
    int i;

    i = 0;
    name = basename(file);
    msg = strerror(errno);
    write (2, "ft_tail: ", 8);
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

int main(int argc, char **argv)
{
    int fd;
    int i;
    char buffer[30000];
    int ret;
    int N;
    int total;
    int start;
    int j;
    
    i = 2;
    if (argc < 3)
    {
        write(2, "File missing.\n", 14);
        return 1;
    }
    N = ft_atoi(argv[1]);
    while (i < argc)
    {
        fd = open(argv[i], O_RDONLY);
        if (fd == -1)
        {
            print_error(argv[i]);
            i++;
            continue;
        }
        total = 0;
        while ((ret = read(fd, buffer, 30000)) > 0)
            total += ret;
        j = 0;
        start = total - N;
        if (start < 0)
            start = 0;
        while (start + j < total)
        {
            write (1, &buffer[start + j], 1);
            j++;
        }
        close(fd);
        i++;
    }
    return 0;
}
