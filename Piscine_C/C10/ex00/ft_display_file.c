/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_display_file.c                                  :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/10 21:05:05 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/10 21:35:12 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include <unistd.h>
#include <fcntl.h>

int main(int argc, char **argv)
{
    int ret;
    char buffer[1024];
    int fd;

    if (argc > 2)
    {
        write (2, "Too many arguments.", 19);
        return 1;
    }
    if (argc < 2)
    {
        write (2, "File name missing.", 18);
        return 1;
    }
    fd = open(argv[1], O_RDONLY);
    if (fd == -1)
    {
        write (2, "Cannot read file.", 17);
        return 1;
    }
    while ((ret = read(fd, buffer, 1024)) > 0)
        write (1, buffer, ret);
    close(fd);
    return 0;
}
